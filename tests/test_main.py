import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db
from app.services.importer import import_customers


@pytest.fixture
def session(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'test.db'}")
    Base.metadata.create_all(engine)
    TestSession = sessionmaker(bind=engine)
    with TestSession() as db:
        yield db
    engine.dispose()


@pytest.fixture
def client(session, monkeypatch):
    monkeypatch.setenv("AI_MODE", "mock")
    def override_db():
        return session
    app.dependency_overrides[get_db] = override_db
    try:
        yield TestClient(app)
    finally:
        app.dependency_overrides.clear()


def test_crud(client):
    data = {'name': 'Anna', 'city': 'Brossard', 'amount': '120.50'}
    response = client.post('/customers', json=data)
    assert response.status_code == 201
    customer_id = response.json()['id']
    assert client.get('/customers').status_code == 200
    assert len(client.get('/customers?city=Brossard').json()) == 1
    assert client.get('/customers?city=Toronto').json() == []
    assert client.get(f'/customers/{customer_id}').json()['name'] == 'Anna'
    data['name'] = 'Sara'
    assert client.put(f'/customers/{customer_id}', json=data).json()['name'] == 'Sara'
    assert client.delete(f'/customers/{customer_id}').status_code == 200
    assert client.get(f'/customers/{customer_id}').status_code == 404

def test_validation(client):
    assert client.post('/customers', json={'name':'A','city':'B','amount':-1}).status_code == 422
    assert client.put('/customers/9999', json={'name':'A','city':'B','amount':1}).status_code == 404
    assert client.delete('/customers/9999').status_code == 404

def test_ai(client):
    assert client.post('/ask', json={'text':'Hello'}).json()['answer'] == 'Mock answer: Hello'

def test_csv(tmp_path, client, session):
    file = tmp_path / 'sample.csv'
    file.write_text('name,city,amount\nAlex,Toronto,10\n')
    db = session
    try:
        assert import_customers(db, file)['inserted'] == 1
        file.write_text('name,city,amount\nAlex,Toronto,10\nBad,Toronto,-1\n')
        assert import_customers(db, file)['inserted'] == 0
        assert len(client.get('/customers?city=Toronto').json()) == 1
    finally:
        db.close()

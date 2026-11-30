import time
from fastapi import FastAPI, BackgroundTasks, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, Base, get_db, SessionLocal
from models import TaskModel
from schemas import TaskCreate, TaskResponse

# Cria as tabelas automaticamente ao iniciar (se não existirem)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI Async Tasks",
    description="API para gerenciamento de processamento assíncrono em segundo plano",
    version="1.0.0"
)

# Função que executa em background (simulando uma tarefa demorada)
def process_heavy_task(task_id: str):
    # Como o background roda após a resposta HTTP, abrimos uma sessão própria do banco
    db = SessionLocal()
    try:
        task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
        if task:
            # Atualiza para processando
            task.status = "PROCESSING"
            db.commit()
            
            # Simulando um trabalho pesado (ex: processar lote, gerar relatório, etc.)
            time.sleep(8)
            
            # Conclui a tarefa
            task.status = "COMPLETED"
            task.result = f"Sucesso! Dados processados: {task.input_payload}"
            db.commit()
    finally:
        db.close()

@app.post("/tasks/", response_model=TaskResponse, status_code=201)
def create_task(
    task_data: TaskCreate, 
    background_tasks: BackgroundTasks, 
    db: Session = Depends(get_db)
):
    # Cria o registro inicial com status PENDING
    new_task = TaskModel(
        task_type=task_data.task_type,
        input_payload=task_data.input_payload,
        status="PENDING"
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    
    # Agenda a tarefa para rodar em segundo plano logo após responder o cliente
    background_tasks.add_task(process_heavy_task, new_task.id)
    
    return new_task

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task_status(task_id: str, db: Session = Depends(get_db)):
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return task
import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, DateTime, Text
from database import Base

class TaskModel(Base):
    __tablename__ = "tasks"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    task_type = Column(String, nullable=False)        # Ex: "relatorio_vendas", "processamento_lote"
    input_payload = Column(Text, nullable=False)      # Dados enviados para processar
    status = Column(String, default="PENDING")        # PENDING -> PROCESSING -> COMPLETED / FAILED
    result = Column(Text, nullable=True)              # Resultado final após o processamento
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc)
    )
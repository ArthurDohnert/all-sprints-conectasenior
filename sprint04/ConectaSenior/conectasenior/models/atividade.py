from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import relationship

from conectasenior.db.engine import Base


class Atividade(Base):
    __tablename__ = "atividades"

    id = Column(Integer, primary_key=True)
    titulo = Column(String(200), nullable=False)
    descricao = Column(Text, nullable=True)
    tipo = Column(String(20), nullable=False)  # cognitiva/fisica/social/jogo
    data_hora = Column(DateTime, nullable=False)
    duracao_minutos = Column(Integer, nullable=False, default=60)
    link_externo = Column(String(255), nullable=True)
    criado_por_id = Column(Integer, ForeignKey("usuarios.id"), nullable=True)

    criado_por = relationship("Usuario", foreign_keys=[criado_por_id])
    participacoes = relationship(
        "Participacao", back_populates="atividade", cascade="all, delete-orphan"
    )


class Participacao(Base):
    __tablename__ = "participacoes"
    __table_args__ = (UniqueConstraint("senior_id", "atividade_id"),)

    id = Column(Integer, primary_key=True)
    senior_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    atividade_id = Column(Integer, ForeignKey("atividades.id"), nullable=False)
    presenca = Column(String(20), default="ausente")  # ausente/completa/parcial
    data_registro = Column(DateTime, nullable=True)

    senior = relationship("Usuario", foreign_keys=[senior_id])
    atividade = relationship("Atividade", back_populates="participacoes")

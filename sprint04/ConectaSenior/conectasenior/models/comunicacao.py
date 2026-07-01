from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from conectasenior.db.engine import Base


class Mensagem(Base):
    __tablename__ = "mensagens"

    id = Column(Integer, primary_key=True)
    remetente_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    destinatario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    conteudo = Column(Text, nullable=False)
    tipo = Column(String(10), default="texto")  # texto/audio/video
    data_envio = Column(DateTime, nullable=False)
    lida = Column(Boolean, default=False)

    remetente = relationship("Usuario", foreign_keys=[remetente_id])
    destinatario = relationship("Usuario", foreign_keys=[destinatario_id])


class Notificacao(Base):
    __tablename__ = "notificacoes"

    id = Column(Integer, primary_key=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    tipo = Column(String(20), nullable=False)  # lembrete/comunicado/cancelamento/confirmacao/nova_mensagem
    titulo = Column(String(200), nullable=False)
    conteudo = Column(Text, nullable=True)
    data_envio = Column(DateTime, nullable=False)
    lida = Column(Boolean, default=False)

    usuario = relationship("Usuario", foreign_keys=[usuario_id])

import datetime

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text

from conectasenior.db.engine import Base


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    nome = Column(String(120), nullable=False)
    email = Column(String(120), unique=True, nullable=True)
    telefone = Column(String(30), unique=True, nullable=True)
    senha_hash = Column(String(64), nullable=False)
    foto_perfil = Column(String(255), nullable=True)
    data_cadastro = Column(DateTime, default=datetime.datetime.utcnow)
    ativo = Column(Boolean, default=True)
    tipo_perfil = Column(String(10), nullable=False)  # "senior" ou "tutor"
    tutor_id = Column(Integer, ForeignKey("usuarios.id"), nullable=True)
    preferencias_acessibilidade = Column(Text, nullable=True)
    organizacao = Column(Text, nullable=True)

    @property
    def iniciais(self):
        partes = self.nome.split()
        if len(partes) >= 2:
            return partes[0][0].upper() + partes[-1][0].upper()
        return partes[0][:2].upper()

    @property
    def primeiro(self):
        return self.nome.split()[0]

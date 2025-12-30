from sqlalchemy import func, select, Column, Integer, String, ForeignKey, create_engine, inspect # Importe o inspect aqui
from sqlalchemy.orm import declarative_base, relationship, Session

Base = declarative_base()

class User(Base):
    __tablename__ = 'users_account'
    
    # Define columns
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    fullname = Column(String)

    # Define relationship to Address
    addresses = relationship("Address", back_populates="user", cascade="all, delete-orphan")

    def __repr__(self):
        return f"User(id={self.id}, name='{self.name}', fullname='{self.fullname}')"
    
class Address(Base):
    __tablename__ = 'address'
    
    # Define columns
    id = Column(Integer, primary_key=True)
    email_address = Column(String(30), nullable=False)
    user_id = Column(Integer, ForeignKey('users_account.id'), nullable=False)

    user = relationship("User", back_populates="addresses")

    def __repr__(self):
        return f"Address(id={self.id}, email_address='{self.email_address}')"

print(User.__tablename__)
print(Address.__tablename__)

engine = create_engine('sqlite:///:memory:', echo=True)
Base.metadata.create_all(engine)

print("Tables created successfully.")

inspector_engine = inspect(engine)
print(inspector_engine.has_table("users_account"))  # Should return True

print(inspector_engine.get_table_names())  # Should list all table names in the database
print(inspector_engine.default_schema_name)

with Session(engine) as session:
    new_user = User(
        name='John',
        fullname='John Doe',
        addresses = [Address(email_address='johndoe@teste.com.br')]
    )

    session.add(new_user)

    new_user = User(
        name='Sandy',
        fullname='Sandy Doe',
        addresses = [Address(email_address='sandydoe@teste.com.br'),
                     Address(email_address='sandy_doe@teste.com.br')]
    )

    session.add(new_user)

    new_user = User(
        name='Patrick',
        fullname='Patrick Doe'
    )

    session.add(new_user)
    session.commit()

stmt = select(User).where(User.name.in_(['John', 'Sandy']))
for user in session.scalars(stmt):
    print(user)

stmt_addr = select(Address).where(Address.user_id == 2)
for address in session.scalars(stmt_addr):
    print(address)

print(select(User).order_by(User.fullname.desc()))

stmt_order = select(User).order_by(User.fullname.desc())
    
for user in session.scalars(stmt_order):
    print(user)

stmt_join = select(User.fullname, Address.email_address).join_from(Address, User)
for row in session.execute(stmt_join):
    print(f"Nome: {row.fullname} - E-mail: {row.email_address}")

connection = engine.connect()
results = connection.execute(stmt_join).fetchall()
for resulin in results:
    print(resulin)

smtm_count = select(func.count('*')).select_from(User)
for result in session.execute(smtm_count):
    print(f"Total de usuários: {result[0]}")
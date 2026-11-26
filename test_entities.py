import sys, os
sys.path.insert(0, os.path.join(os.getcwd(), 'src'))

from Core.Domain.authentication_entities.user import User
from Core.Domain.authentication_entities.role import Role
from Core.Domain.authentication_entities.customer import Customer
from Core.Domain.authentication_entities.action import Action
from Core.Domain.authentication_entities.rule import Rule
from Core.Domain.authentication_entities.rule_action import RuleAction
from Core.Domain.authentication_entities.setting import Setting

entities = [User, Role, Customer, Action, Rule, RuleAction, Setting]
for entity in entities:
    print(f'{entity.__name__}: has __tablename__ = {hasattr(entity, "__tablename__")}')
    if hasattr(entity, '__tablename__'):
        print(f'  Table name: {entity.__tablename__}')
        print(f'  Has __table__: {hasattr(entity, "__table__")}')
        if hasattr(entity, '__table__'):
            print(f'  Table: {entity.__table__}')
    print()

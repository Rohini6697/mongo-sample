from mongoengine import Document, StringField, IntField


class Person(Document):
    name = StringField(required=True, max_length=100)
    age = IntField(required=True)
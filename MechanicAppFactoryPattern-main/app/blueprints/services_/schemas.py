from app.extensions import ma
from app.models import Services

class ServiceSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Services
        include_fk = True 
        

service_schema = ServiceSchema()
services_schema = ServiceSchema(many=True)




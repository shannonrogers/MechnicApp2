from .schemas import service_schema, services_schema
from flask import request, jsonify
from marshmallow import ValidationError
from app.models import Services, Mechanics, db
from . import services_bp

#create ticket
@services_bp.route('', methods=['POST'])
def create_service():
    try:
        data = service_schema.load(request.json)
    except ValidationError as e:
        return jsonify(e.messages), 400
    
    new_service = Services(**data)
    db.session.add(new_service)
    db.session.commit()
    return service_schema.jsonify(new_service), 201

#assign mechanic
@services_bp.route('/<int:service_id>/assign-mechanic/<int:mechanic_id>', methods=['PUT'])
def assign_mechanic(service_id, mechanic_id): 
    service = db.session.get(Services, service_id)
    mechanic = db.session.get(Mechanics, mechanic_id)

    if not service or not mechanic: 
        return jsonify({"error": "Service or Mechanic not found"}), 400
    
    service.mechanics.append(mechanic)
    db.session.commit()
    return service_schema.jsonify(service), 200

#remove mechanic
@services_bp.route('/<int:service_id>/remove-mechanic/<int:mechanic_id>', methods=['PUT'])
def remove_mechanic(service_id, mechanic_id):
    service = db.session.get(Services, service_id)
    mechanic = db.session.get(Mechanics, mechanic_id)

    if not service or not mechanic:
        return jsonify({"error": "Service or Mechanic not found"}), 404

    if mechanic in service.mechanics:
        service.mechanics.remove(mechanic)
        db.session.commit()

    return service_schema.jsonify(service), 200

#read all tickets
@services_bp.route('', methods=['GET'])
def read_services():
    services = db.session.query(Services).all()
    print(services)
    return services_schema.jsonify(services), 200


from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.application import Application

applications_bp = Blueprint(
    "applications",
    __name__,
    url_prefix="/applications"
)

@applications_bp.route("",methods=["POST"])
def create_application():
    data=request.get_json(silent=True)
    
    if not isinstance(data,dict):
        return jsonify({"error":"Request Body must be valid JSON"}),400
    
    company=data.get("company")
    role=data.get("role")
    
    if not role or not company:
        return jsonify({"error":"company or role required"}),400
    
    application =Application(
        company=company,
        role=role
    )
    try:
        db.session.add(application)
        db.session.commit()
    except Exception:
        db.session.rollback()
        return jsonify({"error":"Failed to create Application"}),500
    return jsonify({
        "message": "Application created successfully",
        "application": {
            "id": application.id,
            "company": application.company,
            "role": application.role,
            "status": application.status
        }
    }), 201
    
    


@applications_bp.route("", methods=["GET"])
def get_applications():

    applications = Application.query.all()

    job_applications = []

    for job in applications:
        job_applications.append({
            "id": job.id,
            "company": job.company,
            "role": job.role,
            "status": job.status
        })

    return jsonify({
        "applications": job_applications
    }), 200


@applications_bp.route("/<int:application_id>", methods=["GET"])
def get_applicationsById(application_id):

    job = db.session.get(Application, application_id)
    if job is None:
        return jsonify({
            "error": "Application not found"
        }), 404
   

    
    job_application={
            "id": job.id,
            "company": job.company,
            "role": job.role,
            "status": job.status
        }

    return jsonify({
        "applications": job_application
    }), 200
    

@applications_bp.route("/<int:application_id>", methods=["DELETE"])
def delete_application(application_id):

    job = db.session.get(Application, application_id)

    if job is None:
        return jsonify({
            "error": "Application not found"
        }), 404

    try:
        db.session.delete(job)
        db.session.commit()

    except Exception:
        db.session.rollback()
        return jsonify({
            "error": "Failed to delete application"
        }), 500

    return jsonify({
        "message": "Application deleted successfully"
    }), 200



@applications_bp.route("/<int:application_id>", methods=["PATCH"])
def update_application(application_id):

    job = db.session.get(Application, application_id)

    if job is None:
        return jsonify({
            "error": "Application not found"
        }), 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Valid JSON body required"}), 400

    new_status = data.get("status")

    if not new_status:
        return jsonify({"error": "Status is required"}), 400

    allowed_statuses = ["Applied", "Interview", "Selected", "Rejected"]

    if new_status not in allowed_statuses:
        return jsonify({"error": "Invalid status"}), 400

    try:
        job.status = new_status
        db.session.commit()

    except Exception:
        db.session.rollback()
        return jsonify({
            "error": "Failed to update application"
        }), 500

    return jsonify({
        "message": "Application updated successfully",
        "application": {
            "id": job.id,
            "company": job.company,
            "role": job.role,
            "status": job.status
        }
    }), 200



@applications_bp.route("/<int:application_id>", methods=["PUT"])
def update_applicationPUT(application_id):

    job = db.session.get(Application, application_id)

    if job is None:
        return jsonify({
            "error": "Application not found"
        }), 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Valid JSON body required"}), 400

    new_status = data.get("status")
    new_role=data.get("role")
    new_company=data.get("company")

    if not new_company or not new_role or not new_status:
        
        return jsonify({"error":"Company and role and status are required"}),400

    allowed_statuses = ["Applied", "Interview", "Selected", "Rejected"]

    if new_status not in allowed_statuses:
        return jsonify({"error": "Invalid status"}), 400

    try:
        job.status = new_status
        job.role=new_role
        job.company=new_company
        db.session.commit()

    except Exception:
        db.session.rollback()
        return jsonify({
            "error": "Failed to update application"
        }), 500

    return jsonify({
        "message": "Application updated successfully",
        "application": {
            "id": job.id,
            "company": job.company,
            "role": job.role,
            "status": job.status
        }
    }), 200

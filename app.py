from flask import Flask, jsonify, request,abort
from flask_sqlalchemy import SQLAlchemy

app=Flask(__name__)

# @app.get("/")
# def home():
#     return jsonify({"message":"Welcome To Job Tracker API"})


# @app.get("/about")
# def about():
#     return jsonify({
#         "project":"Job tracker API",
#         "version":"3.1.3"
#     })
    
# # @app.get("/health")
# # def health():
# #     response= jsonify({
# #         "status":"healthy",
# #         "method": request.method
# #     })
# #     response.headers["X-App-Name"] = "JobTracker"
    
# #     return response

# @app.get("/health")
# def health():
#     return jsonify({
#         "status": "healthy",
#         "method": request.method
#     })
    
# @app.before_request
# def before_request():
#     print(f"Incoming request: {request.method} and path {request.path}")


# # Runs after Flask creates the response
# @app.after_request
# def after_request(response):
#     response.headers["X-Developer"] = "FlaskLearner"
#     return response

# # @app.post("/applications")
# # def applications():
# #     data=request.get_json()
# #     company=data["company"]
# #     role=data["role"]
    
# #     return jsonify({
# #         "company":company,
# #         "role":role,
# #         "message":"Application Submited Sucesfully"
# #     }),201

# #post applicatrion using .get()
# # @app.post("/applications")
# # def applications():
# #     data = request.get_json(silent=True)
# #     if not isinstance(data, dict):
# #         return jsonify({"error": "JSON object required"}), 400
# #     company=data.get("company")
# #     role=data.get("role")
    
# #     if not company or not role:
# #         return jsonify({"error":"Comapany or role required"}),400
    
# #     return jsonify({
# #         "company":company,
# #         "role":role,
# #         "message":"Application Submited Sucesfully"
# #     }),201

# # @app.post("/applications")
# # def applications():
# #     data = request.get_json(silent=True)

# #     if not isinstance(data, dict):
        
# #         return error_response("JSON object required",status_code=400)

# #     company = data.get("company")
# #     role = data.get("role")

# #     if not company or not role:
# #         return error_response("Company and role are required",status_code=400)

# #     new_application = {
# #         "id": max((job["id"] for job in jobs), default=0) + 1,
# #         "company": company,
# #         "role": role,
# #         "status": data.get("status", "Applied")
# #     }

# #     jobs.append(new_application)

# #     return success_response(
# #         "Application created successfully",
# #         new_application,
# #         status_code=201
# #     )

# #Error conflict 
# @app.post("/applications")
# def applications():
#     data = request.get_json(silent=True)

#     if not isinstance(data, dict):
        
#         return error_response("JSON object required",status_code=400)

#     company = data.get("company")
#     role = data.get("role")

#     if not company or not role:
#         return error_response("Company and role are required",status_code=400)
    
#     for job in jobs:
#         if job["company"].lower()==company.lower() and job["role"].lower()==role.lower():
#             return error_response("Application for this company and role already exists",status_code=409)
        

#     new_application = {
#         "id": max((job["id"] for job in jobs), default=0) + 1,
#         "company": company,
#         "role": role,
#         "status": data.get("status", "Applied")
#     }

#     jobs.append(new_application)

#     return success_response(
#         "Application created successfully",
#         new_application,
#         status_code=201
#     )
# jobs = [
#     {"id":1,"company": "IBM", "role": "Java Developer", "status": "Rejected"},
#     {"id":2,"company": "Amazon", "role": "SDE", "status": "Rejected"},
#     {"id":3,"company": "IBM", "role": "Backend Developer", "status": "Rejected"},
#     {"id":4,"company": "Google", "role": "SDE", "status": "Applied"}
# ]

# ALLOWED_STATUSES = [
#     "Applied",
#     "Interview",
#     "Selected",
#     "Rejected"
# ]
# # @app.get("/applications/<int:application_id>")
# # def get_application_id(application_id):
# #     for job in jobs:
# #         if job["id"]==application_id:
# #             return jsonify(job),200
# #     return jsonify({"message":"Job with this APplication Id Not found"}),404

# @app.get("/applications/<int:application_id>")
# def get_application_id(application_id):
#     for job in jobs:
#         if job["id"]==application_id:
#             return success_response("Application Retrieved Successfully",job)
    
#     return error_response("job with this APplication Id Not found",status_code=404)


# @app.get("/applications")
# def get_application():
#     job_applications=[]
#     for job in jobs:
#         job_applications.append(job)
#     return success_response("Application Retrieved Successfully",job_applications,status_code=200)
    
#     return error_response("job with this APplication Id Not found",status_code=404)


# def success_response(message,data,status_code):
#     return jsonify({
#         "success":True,
#         "message":message,
#         "data":data
#     }),status_code


# def error_response(message,status_code=400):
#     return jsonify({
#         "success":False,
#         "message":message,
#         "data":None
#     }),status_code
    
# @app.patch("/applications/<int:application_id>")
# def update_application(application_id):
#     data = request.get_json(silent=True)

#     if not isinstance(data, dict):
#         return error_response("JSON object required", 400)

#     new_status = data.get("status")

#     if not new_status:
#         return error_response("Status is required", 400)

#     if new_status not in ALLOWED_STATUSES:
#         return error_response("This status is not allowed", 400)

#     for job in jobs:
#         if job["id"] == application_id:
#             if job["status"] in ["Rejected", "Selected"]:
#                 return error_response("Status cannot be updated", 409)
                
#             job["status"] = new_status
#             return success_response(
#                 "Application updated successfully",
#                 job
#             )

#     return error_response("Application not found", 404)

# @app.delete("/applications/<int:application_id>")
# def delete_application(application_id):
#     for job in jobs:
#             if job["id"]==application_id:
#                 jobs.remove(job)
#                 return jsonify({"message":"Job Deleted"}),200
#     return jsonify({"message":"Job with this APplication Id Not found"}),404

# #Put
# @app.put("/applications/<int:application_id>")
# def replace_application(application_id):
#     data = request.get_json(silent=True)
#     if not isinstance(data,dict):
#         return jsonify({
#             "error":"JSON Object required"
#         }),400
#     company=data.get("company")
#     role=data.get("role")
#     status=data.get("status")
    
#     if not company or not role or not status:
#         return jsonify({"error":"company,role,status Required"}),400
#     for job in jobs:
#         if job["id"]==application_id:
#             job["company"]=company
#             job["role"]=role
#             job["status"]=status
#             return jsonify(job),200
#     return jsonify({"error": "Application not found"}), 404
    
    
# # @app.get("/search")
# # def search():
# #     company=request.args.get("company")
# #     status=request.args.get("status")
# #     filtered_jobs=[]
# #     for job in jobs:
# #         if job["company"]==company and job["status"]==status:
# #             filtered_jobs.append(job)
# #     return jsonify(filtered_jobs)

# #Optional Query Paaramtere

# @app.get("/search")
# def search():
#     company=request.args.get("company")
#     status=request.args.get("status")
#     filtered_jobs=[]
#     for job in jobs:
#         if (not company or job["company"] ==company)and \
#             (not status or job["status"]==status):
#             filtered_jobs.append(job)
#     return jsonify(filtered_jobs)


# @app.errorhandler(400)
# def not_found400(error):
#     return jsonify({
#         "error": error.description,
#         "status": 400
#     }),400

# @app.errorhandler(405)
# def meth_notAllowed(error):
#     return jsonify({
#     "error": "Methodd not allowed",
#     "status": 405
# }),405

# @app.errorhandler(404)
# def not_found404(error):
#     return jsonify({
#          "error": "The requestedd resource was not found",
#         "status": 404
#     }),404

# @app.errorhandler(500)
# def internal_server_error(error):
#     return error_response(
#         "An unexpected server error occurred",
#         500
#     )

# @app.get("/test-server-error")
# def test_server_error():
#     try:
#       result = 10 / 0
#     except ZeroDivisionError:
#         abort(500)
#     return jsonify({"result": result})

# @app.get("/test-error")
# def testingError():
#     abort(404)

# @app.get("/test-500")
# def test_500():
#     abort(500)
  
# #Todays Challenge

# @app.get("/challenge")
# def challenge():
#     company=request.args.get("company")
#     status=request.args.get("status")
#     filtered_jobs=[]
    
#     for job in jobs:
#         if (not company or job["company"] ==company)and \
#             (not status or job["status"]==status):
#             filtered_jobs.append(job)
            
#     return jsonify({
#              "count": len(filtered_jobs),
#             "applications":filtered_jobs
#         })
      
# @app.get("/applications/paginated")
# def appl_pagination():
#     company=request.args.get("company")
#     status=request.args.get("status")
#     filtered_jobs =[]
#     for job in jobs:
#         if (not company or job["company"].lower() ==company.lower())and \
#             (not status or job["status"].lower()==status.lower()):
#                 filtered_jobs.append(job)
#     try:
#         page=int(request.args.get("page",1))
#         limit=int(request.args.get("limit",10))
#     except ValueError:
#         return error_response("Page and limit must be integers",400)
#     if page < 1 or limit < 1:
#         return error_response("Page and limit must be positive",400)
#     start=(page-1)*limit
#     end=start+limit
#     applications=filtered_jobs[start:end]
#     result={
#         "page": page,
#         "limit": limit,
#         "total": len(filtered_jobs),
#         "applications": applications
#     }
#     return success_response("Applications retrieved successfully", result,status_code=200)
          
    
# if __name__=="__main__":
#     app.run(debug=True)


#From Here we will use DB and SQLAchemy

app.config["SQLACHEMY_DATABASE_URI"]=(
    "postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/job_tracker"
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False

db=SQLAchemy(app)
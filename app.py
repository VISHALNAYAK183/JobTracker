from flask import Flask, jsonify, request,abort

app=Flask(__name__)

@app.get("/")
def home():
    return jsonify({"message":"Welcome To Job Tracker API"})


@app.get("/about")
def about():
    return jsonify({
        "project":"Job tracker API",
        "version":"3.1.3"
    })
    
# @app.get("/health")
# def health():
#     response= jsonify({
#         "status":"healthy",
#         "method": request.method
#     })
#     response.headers["X-App-Name"] = "JobTracker"
    
#     return response

@app.get("/health")
def health():
    return jsonify({
        "status": "healthy",
        "method": request.method
    })
    
@app.before_request
def before_request():
    print(f"Incoming request: {request.method} and path {request.path}")


# Runs after Flask creates the response
@app.after_request
def after_request(response):
    response.headers["X-Developer"] = "FlaskLearner"
    return response

# @app.post("/applications")
# def applications():
#     data=request.get_json()
#     company=data["company"]
#     role=data["role"]
    
#     return jsonify({
#         "company":company,
#         "role":role,
#         "message":"Application Submited Sucesfully"
#     }),201

#post applicatrion using .get()
@app.post("/applications")
def applications():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400
    company=data.get("company")
    role=data.get("role")
    
    if not company or not role:
        return jsonify({"error":"Comapany or role required"}),400
    
    return jsonify({
        "company":company,
        "role":role,
        "message":"Application Submited Sucesfully"
    }),201

jobs = [
    {"id":1,"company": "IBM", "role": "Java Developer", "status": "Rejected"},
    {"id":2,"company": "Amazon", "role": "SDE", "status": "Rejected"},
    {"id":3,"company": "IBM", "role": "Backend Developer", "status": "Rejected"},
    {"id":4,"company": "Google", "role": "SDE", "status": "Applied"}
]

# @app.get("/applications/<int:application_id>")
# def get_application_id(application_id):
#     for job in jobs:
#         if job["id"]==application_id:
#             return jsonify(job),200
#     return jsonify({"message":"Job with this APplication Id Not found"}),404

@app.get("/applications/<int:application_id>")
def get_application_id(application_id):
    for job in jobs:
        if job["id"]==application_id:
            return jsonify(job),200
    return jsonify({"message":"Job with this APplication Id Not found"}),404


@app.patch("/applications/<int:application_id>")
def update_application(application_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data.get("status"):
        return jsonify({"error": "Status is required"}), 400
    newStatus=data.get("status")
    for job in jobs:
        if job["id"]==application_id:
            job["status"]=newStatus
            return jsonify(job),200
    return jsonify({"message":"Job with this APplication Id Not found"}),404
    
@app.delete("/applications/<int:application_id>")
def delete_application(application_id):
    for job in jobs:
            if job["id"]==application_id:
                jobs.remove(job)
                return jsonify({"message":"Job Deleted"}),200
    return jsonify({"message":"Job with this APplication Id Not found"}),404

#Put
@app.put("/applications/<int:application_id>")
def replace_application(application_id):
    data = request.get_json(silent=True)
    if not isinstance(data,dict):
        return jsonify({
            "error":"JSON Object required"
        }),400
    company=data.get("company")
    role=data.get("role")
    status=data.get("status")
    
    if not company or not role or not status:
        return jsonify({"error":"company,role,status Required"}),400
    for job in jobs:
        if job["id"]==application_id:
            job["company"]=company
            job["role"]=role
            job["status"]=status
            return jsonify(job),200
    return jsonify({"error": "Application not found"}), 404
    
    
# @app.get("/search")
# def search():
#     company=request.args.get("company")
#     status=request.args.get("status")
#     filtered_jobs=[]
#     for job in jobs:
#         if job["company"]==company and job["status"]==status:
#             filtered_jobs.append(job)
#     return jsonify(filtered_jobs)

#Optional Query Paaramtere

@app.get("/search")
def search():
    company=request.args.get("company")
    status=request.args.get("status")
    filtered_jobs=[]
    for job in jobs:
        if (not company or job["company"] ==company)and \
            (not status or job["status"]==status):
            filtered_jobs.append(job)
    return jsonify(filtered_jobs)


@app.errorhandler(400)
def not_found400(error):
    return jsonify({
        "error": error.description,
        "status": 400
    }),400

@app.errorhandler(405)
def meth_notAllowed(error):
    return jsonify({
    "error": "Methodd not allowed",
    "status": 405
}),405

@app.errorhandler(404)
def not_found404(error):
    return jsonify({
         "error": "The requestedd resource was not found",
        "status": 404
    }),404

@app.errorhandler(500)
def internal_server_error(error):
    return jsonify({
        "error": "Internal server error",
        "status": 500
    }), 500

@app.get("/test-server-error")
def test_server_error():
    try:
      result = 10 / 0
    except ZeroDivisionError:
        abort(500)
    return jsonify({"result": result})

@app.get("/test-error")
def testingError():
    abort(404)
  
#Todays Challenge

@app.get("/challenge")
def challenge():
    company=request.args.get("company")
    status=request.args.get("status")
    filtered_jobs=[]
    
    for job in jobs:
        if (not company or job["company"] ==company)and \
            (not status or job["status"]==status):
            filtered_jobs.append(job)
            
    return jsonify({
             "count": len(filtered_jobs),
            "applications":filtered_jobs
        })
      
@app.get("/applications/paginated")
def appl_pagination():
  
    try:
        page=int(request.args.get("page",1))
        limit=int(request.args.get("limit",10))
    except ValueError:
        abort(400,description="Page and limit must be integers")
    if page < 1 or limit < 1:
        abort(400, description="Page and limit must be positive")
    start=(page-1)*limit
    end=start+limit
    applications=jobs[start:end]
    return jsonify({"page":page,
             "limit":limit,
             "total":len(jobs),
             "applications":applications})
          
    
if __name__=="__main__":
    app.run(debug=True)
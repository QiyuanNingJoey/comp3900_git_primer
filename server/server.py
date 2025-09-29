from flask import Flask, jsonify, request, abort
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
students = {

}
groups = {

}
@app.route('/api/groups', methods=['GET'])
def get_groups():
    """
    Route to get all groups
    return: Array of group objects
    """
    # TODO: (sample response below)
    return jsonify(list(groups.values()))

@app.route('/api/students', methods=['GET'])
def get_students():
    """
    Route to get all students
    return: Array of student objects
    """
    # TODO: (sample response below)
    # Note: These are sample hardcoded values, in your implementation you must handle ANY name
    return jsonify(list(students.values()))

@app.route('/api/groups', methods=['POST'])
def create_group():
    """
    Route to add a new group
    param groupName: The name of the group (from request body)
    param members: Array of member names (from request body)
    return: The created group object
    """

    # Getting the request body (DO NOT MODIFY)
    group_data = request.json
    group_name = group_data.get("groupName")
    group_members = group_data.get("members")
    
    # TODO: implement storage of a new group and return their info (sample response below)
    # Note: New students can be created from creating a group, how this is handled is up to you

    if not group_name:
        abort(400, "Group name should not be empty")
    if groups:
        new_group_id = max(groups.keys()) + 1
    else:
        new_group_id = 1
    
    groups[new_group_id] = {
        "id": new_group_id,
        "groupName": group_name,
        "members": []
    }
    
    for s in group_members:
        if not students:
            students[1] = {"id": 1, "name": s}
            groups[1]["members"].append(1)
        else:
            exits_id = None
            for student_id, student in students.items():
                if student["name"] == s:
                    exits_id = student_id
                    

            if exits_id is None:
                new_student_id = max(students.keys()) + 1
                students[new_student_id] = {"id": new_student_id, "name": s}
                exits_id = new_student_id

            groups[new_group_id]["members"].append(exits_id)
    
    return jsonify(groups[new_group_id])

@app.route('/api/groups/<int:group_id>', methods=['DELETE'])
def delete_group(group_id):
    """
    Route to delete a group by ID
    param group_id: The ID of the group to delete
    return: Empty response with status code 204
    """
    # TODO: (delete the group with the specified id)
    if group_id not in groups:
        abort(404, "group not found")
    
    del groups[group_id]
    return '', 204  # Return 204 (do not modify this line)

@app.route('/api/groups/<int:group_id>', methods=['GET'])
def get_group(group_id):
    """
    Route to get a group by ID (for fetching group members)
    param group_id: The ID of the group to retrieve
    return: The group object with member details
    """
    # TODO: (sample response below)
    if group_id not in groups:
        abort(404, "group not found")
              
    group = groups[group_id] 

    group_member = []
    for member_id in group["members"]:
        student = students.get(member_id)
        if student:
            group_member.append(student)
    print(group_member)
    return jsonify({
        "id": group["id"],
        "groupName": group["groupName"],
        "members": group_member
    })
    

@app.route('/api/groups/<int:group_id>/add', methods=['PUT'])
def add_student_to_group(group_id):
    student_data = request.json
    student_id = student_data.get("studentId")

    if group_id not in groups:
        abort(404, "Group not found")
    
    if not student_id:
        abort(404, "Student id should not be empty")

    if student_id not in students:
        abort(404, "Student not found")

    if student_id in groups[group_id]["members"]:
        abort(400, "Student already in group")

    groups[group_id]["members"].append(student_id)

    return jsonify(groups[group_id]), 200

if __name__ == '__main__':
    app.run(port=3902, debug=True)

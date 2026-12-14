from models import EmployeeLeave

def create_leave(db, leave):

    new_leave = EmployeeLeave(
        employee_name=leave.employee_name,
        department=leave.department,
        leave_type=leave.leave_type,
        number_of_days=leave.number_of_days,
        approval_status="Pending"
    )

    db.add(new_leave)
    db.commit()
    db.refresh(new_leave)

    return new_leave
# Get all leave applications
def get_all_leaves(db):

    return db.query(EmployeeLeave).all()

# Get leave application by ID
def get_leave_by_id(db, leave_id):

    leave = db.query(EmployeeLeave).filter(
        EmployeeLeave.leave_id == leave_id
    ).first()

    return leave

# Update leave approval status
def update_leave(db, leave_id, leave_data):

    leave = get_leave_by_id(db, leave_id)

    if leave is None:
        return None

    leave.approval_status = leave_data.approval_status

    db.commit()
    db.refresh(leave)

    return leave
# Delete leave application
def delete_leave(db, leave_id):

    leave = get_leave_by_id(db, leave_id)

    if leave is None:
        return None

    db.delete(leave)
    db.commit()

    return leave

# Get all pending leave applications
def get_pending_leaves(db):

    leaves = db.query(EmployeeLeave).filter(
        EmployeeLeave.approval_status == "Pending"
    ).all()

    return leaves

import models
#  Create a new mission
def create_mission(db, mission):

    new_mission = models.AstronautMission(
        astronaut_name=mission.astronaut_name,
        mission_name=mission.mission_name,
        destination=mission.destination,
        mission_duration=mission.mission_duration,
        mission_status=mission.mission_status
    )

    db.add(new_mission)
    db.commit()
    db.refresh(new_mission)

    return new_mission
#  Get all missions
def get_all_missions(db):

    return db.query(models.AstronautMission).all()

#  Get mission by ID
def get_mission_by_id(db, mission_id):

    return db.query(models.AstronautMission).filter(
        models.AstronautMission.mission_id == mission_id
    ).first()

#  Update mission
def update_mission(db, mission, updated_data):

    mission.astronaut_name = updated_data.astronaut_name
    mission.mission_name = updated_data.mission_name
    mission.destination = updated_data.destination
    mission.mission_duration = updated_data.mission_duration
    mission.mission_status = updated_data.mission_status

    db.commit()
    db.refresh(mission)

    return mission

#  Delete mission
def delete_mission(db, mission):

    db.delete(mission)
    db.commit()

    return True

#  Get all Active missions
def get_active_missions(db):

    return db.query(models.AstronautMission).filter(
        models.AstronautMission.mission_status == "Active"
    ).all()

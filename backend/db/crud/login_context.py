from sqlalchemy.orm import Session
from app.schemas.login_context import LoginContextCreate
from db.models.login_context import LoginContext   


def create_login_context(db: Session, data: LoginContextCreate) -> LoginContext:
    record = LoginContext(
        user_agent=data.user_agent,
        device_type=data.device_type,
        os_name=data.os_name,
        browser_name=data.browser_name,
        login_timestamp_utc=data.login_timestamp_utc,
        timezone=data.timezone,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record
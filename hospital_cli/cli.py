import click
from sqlalchemy.orm import Session
from .database import SessionLocal, engine, Base
from .models import Patient, Doctor, Appointment
from datetime import datetime

@click.group()
def cli():
    """Hospital CLI for managing records."""
    pass

@cli.command()
def init():
    """Initialize the database tables."""
    Base.metadata.create_all(bind=engine)
    click.echo("Database initialized.")

@cli.command()
def list_patients():
    """List all patients."""
    db: Session = SessionLocal()
    patients = db.query(Patient).all()
    for p in patients:
        click.echo(f"{p.id}: {p.name}, {p.phone}, Allergies: {p.allergies}")
    db.close()

@cli.command()
@click.argument('name')
@click.argument('phone')
@click.option('--allergies', default='', help='Allergies')
def add_patient(name, phone, allergies):
    """Add a new patient."""
    db: Session = SessionLocal()
    patient = Patient(name=name, phone=phone, allergies=allergies)
    db.add(patient)
    db.commit()
    click.echo(f"Added patient {name}")
    db.close()

@cli.command()
@click.argument('patient_id', type=int)
@click.option('--name', default=None)
@click.option('--phone', default=None)
@click.option('--allergies', default=None)
def update_patient(patient_id, name, phone, allergies):
    """Update a patient."""
    db: Session = SessionLocal()
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        click.echo("Patient not found.")
        db.close()
        return
    if name:
        patient.name = name
    if phone:
        patient.phone = phone
    if allergies is not None:
        patient.allergies = allergies
    db.commit()
    click.echo(f"Updated patient {patient_id}")
    db.close()

@cli.command()
def list_doctors():
    """List all doctors."""
    db: Session = SessionLocal()
    doctors = db.query(Doctor).all()
    for d in doctors:
        click.echo(f"{d.id}: {d.name}, Specialty: {d.specialty}")
    db.close()

@cli.command()
@click.argument('name')
@click.option('--specialty', default='', help='Specialty')
def add_doctor(name, specialty):
    """Add a new doctor."""
    db: Session = SessionLocal()
    doctor = Doctor(name=name, specialty=specialty)
    db.add(doctor)
    db.commit()
    click.echo(f"Added doctor {name}")
    db.close()

@cli.command()
@click.argument('doctor_id', type=int)
@click.option('--name', default=None)
@click.option('--specialty', default=None)
def update_doctor(doctor_id, name, specialty):
    """Update a doctor."""
    db: Session = SessionLocal()
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        click.echo("Doctor not found.")
        db.close()
        return
    if name:
        doctor.name = name
    if specialty is not None:
        doctor.specialty = specialty
    db.commit()
    click.echo(f"Updated doctor {doctor_id}")
    db.close()

@cli.command()
def list_appointments():
    """List all appointments."""
    db: Session = SessionLocal()
    appts = db.query(Appointment).all()
    for a in appts:
        click.echo(f"{a.id}: Patient {a.patient_id}, Doctor {a.doctor_id}, Date: {a.date}, Status: {a.status}, Diagnosis: {a.diagnosis}, Prescription: {a.prescription}, Notes: {a.notes}")
    db.close()

@cli.command()
@click.argument('patient_id', type=int)
@click.argument('doctor_id', type=int)
@click.argument('date')
@click.option('--status', default='', help='Status')
@click.option('--diagnosis', default='', help='Diagnosis')
@click.option('--prescription', default='', help='Prescription')
@click.option('--notes', default='', help='Notes')
def add_appointment(patient_id, doctor_id, date, status, diagnosis, prescription, notes):
    """Add a new appointment."""
    db: Session = SessionLocal()
    try:
        date_obj = datetime.strptime(date, "%Y-%m-%d").date()
    except ValueError:
        click.echo("Invalid date format. Use YYYY-MM-DD.")
        db.close()
        return
    appt = Appointment(
        patient_id=patient_id,
        doctor_id=doctor_id,
        date=date_obj,
        status=status,
        diagnosis=diagnosis,
        prescription=prescription,
        notes=notes
    )
    db.add(appt)
    db.commit()
    click.echo(f"Added appointment for patient {patient_id} with doctor {doctor_id} on {date}")
    db.close()

@cli.command()
@click.argument('appointment_id', type=int)
@click.option('--status', default=None)
@click.option('--diagnosis', default=None)
@click.option('--prescription', default=None)
@click.option('--notes', default=None)
def update_appointment(appointment_id, status, diagnosis, prescription, notes):
    """Update an appointment."""
    db: Session = SessionLocal()
    appt = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if not appt:
        click.echo("Appointment not found.")
        db.close()
        return
    if status is not None:
        appt.status = status
    if diagnosis is not None:
        appt.diagnosis = diagnosis
    if prescription is not None:
        appt.prescription = prescription
    if notes is not None:
        appt.notes = notes
    db.commit()
    click.echo(f"Updated appointment {appointment_id}")
    db.close()

if __name__ == "__main__":
    cli()

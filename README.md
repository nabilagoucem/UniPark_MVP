# UniPark_MVP
UniPark-Lite: A Smart IoT-Based Parking Occupancy Monitoring and Guided Allocation System for University Campuses
## Description
UniPark-Lite is a simplified intelligent parking management system focused on real-time parking occupancy
detection and guided space allocation within a university campus. The system leverages IoT sensors to
monitor the availability of parking spaces and provides users with guidance toward free parking zones
through a lightweight web or mobile interface.
Unlike full-scale smart parking platforms, UniPark-Lite does not perform biometric or advanced identity
verification. Instead, it classifies users into basic categories (student, faculty, staff) and proposes parking
zones accordingly, based on predefined rules and real-time availability. The system emphasizes simplicity,
rapid deployment, and functional validation within an academic timeframe.
This project serves as a practical introduction to smart campus technologies, combining IoT, basic data
processing, and user interface design.

## Running with Docker

### Prerequisites
[Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running

### First time setup
cd ~/Downloads/UNIPARKVSCODE/UNIPARKVSCODE/UniPark_Project/unipark_final
docker compose up --build


### Every time after
docker compose up

Then open your browser and go to: http://localhost:8000

### Create an admin account (optional)
docker compose exec web python manage.py createsuperuser


### Stop the server
Press Ctrl+C in the terminal.

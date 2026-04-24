import math

# Haversine formula (distance in km)
def calculate_distance(lat1, lon1, lat2, lon2):
    R = 6371  # Earth radius (km)

    d_lat = math.radians(lat2 - lat1)
    d_lon = math.radians(lon2 - lon1)

    a = (
        math.sin(d_lat / 2) ** 2 +
        math.cos(math.radians(lat1)) *
        math.cos(math.radians(lat2)) *
        math.sin(d_lon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return R * c


def match_jobs(user, jobs, max_distance_km=10):
    matched = []

    for job in jobs:
        distance = calculate_distance(
            user.latitude,
            user.longitude,
            job.latitude,
            job.longitude
        )

        if distance <= max_distance_km:
            matched.append({
                "job_id": job.id,
                "title": job.title,
                "pay": job.pay,
                "distance_km": round(distance, 2)
            })

    # Sort by nearest
    matched.sort(key=lambda x: x["distance_km"])

    return matched
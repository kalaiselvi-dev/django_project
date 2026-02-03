from rest_framework.throttling import UserRateThrottle

class project(UserRateThrottle):
    rate="3/min"
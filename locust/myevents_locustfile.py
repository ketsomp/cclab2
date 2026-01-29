from locust import HttpUser, task, between, constant_throughput

class MyEventsUser(HttpUser):
    wait_time = between(1, 2)
    
    def on_start(self):
        self.user_param = "locust_user"

    @task
    def view_my_events(self):
        self.client.get(f"/my-events?user={self.user_param}")

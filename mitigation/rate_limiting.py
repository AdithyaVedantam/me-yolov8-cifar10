QUERY_LIMIT = 1000

class VictimAPI:

    def __init__(self):
        self.query_count = 0

    def predict(self, prediction):

        if self.query_count >= QUERY_LIMIT:
            raise Exception("429 Too Many Requests")

        self.query_count += 1

        return {
            "label": prediction
        }


if __name__ == "__main__":

    api = VictimAPI()

    allowed = 0
    blocked = 0

    for i in range(10000):

        try:
            api.predict(i % 10)
            allowed += 1

        except Exception:
            blocked += 1

    print("\n========== RATE LIMITING API ==========")
    print(f"Maximum Queries : {QUERY_LIMIT}")
    print(f"Allowed         : {allowed}")
    print(f"Blocked         : {blocked}")
    print("Status          : Further extraction prevented")
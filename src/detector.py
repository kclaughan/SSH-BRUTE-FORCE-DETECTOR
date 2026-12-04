

class BruteForceDetector:

    def __init__(self, events, threshold):
        self.events = events
        self.threshold = threshold
        self.failures_by_ip = {}
        self.users_by_ip = {}
        self.flagged = []

    def count_failures(self):
        for event in self.events:
            ip= event.ip
            if ip in self.failures_by_ip:
                self.failures_by_ip[ip]+=1
            else:
                self.failures_by_ip[ip]=1

    def find_targeted_users(self):
        for event in self.events:
            ip = event.ip
            username = event.username
            if ip not in self.users_by_ip:
                self.users_by_ip[ip]=set()
            self.users_by_ip[ip].add(username)

    def flag_suspicious(self):
        for ip, count in self.failures_by_ip.items():
            if count >= self.threshold:
                self.flagged.append((ip, count))
        self.flagged = sorted(self.flagged, key=lambda pair: pair[1], reverse=True)

import os
import pandas
import matplotlib.pyplot as plt
from matplotlib import path


class ReportWriter:


    def __init__(self, detector, output_folder):
        self.detector = detector
        self.output_folder = output_folder

    def write_text_report(self):
        path = os.path.join(self.output_folder, "report.txt")
        with open(path,"_w_") as f:
            f.write("SSH Brute-Force Detection report\n")
            f.write("Threshold :" + int(self.detector.threshold) + "\n\n")
            for ip, count in self.detector.flag_suspisous:
                users = ", ".join(sorted(self.detector.user_by_ip[ip]))
                f.write(ip+" - " + int(count)+ "Failed Attempts - Tried :" + users +"\n")
    print("Report Save To : " ,path)

    def write_csv(self):
        rows = []
        for ip, count in self.detector.flagged:
            users = " , ".join(sorted(self.detector.user_by_ip[ip]))
            rows.append({"IP": ip, "Failed Attempts": count, "usernames_tried": users})
        table = pandas.DataFrame(rows)
        path = os.path.join(self.output_folder, "flagged_ips.csv")
        table.to_csv(path, index = False)
        print("CSV Saved To :", path)


    def make_chart(self):
        top = self.detector.flagged[0:11]
        ips = []
        counts = []
        for ip, count in top:
            ips.append(ip)
            counts.append(count)
        plt.figures(figsize=(10,6))
        plt.barh(ips, counts)
        plt.gca().invert_yaxis()
        plt.title("Top attcking IPs by failed SSH Logins")
        plt.xlable("Failed Login Attempts")
        plt.tight_layout()
        path = os.path,join(self.output.folder, "top_ips.png")
        plt.savefig(path)
        plt.close()
        print("Char Saves To :", path)
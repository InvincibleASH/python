
sizes = ["nano","micro","small","medium","large","xlarge","2xlarge","4xlarge","8xlarge","16xlarge","32xlarge"]

def recommend_instance(instance, cpu):

    inst_type, size = instance.split(".")
    index = sizes.index(size)

    status = ""
    recommendation = instance

    if cpu < 20:
        status = "Underutilized"
        if index > 0:
            recommendation = inst_type + "." + sizes[index-1]
        else:
            recommendation = "Already smallest size"

    elif cpu > 80:
        status = "Overutilized"
        if index < len(sizes)-1:
            recommendation = inst_type + "." + sizes[index+1]
        else:
            recommendation = "Already largest size"

    else:
        status = "Optimized"
        # suggest newer generation
        new_type = inst_type.replace("2","3").replace("3","4")
        recommendation = new_type + "." + size

    return status, recommendation

def print_table(headers, row):

    widths = [max(len(str(h)), len(str(r))) for h, r in zip(headers, row)]

    def border():
        print("+" + "+".join("-"*(w+2) for w in widths) + "+")

    border()
    print("| " + " | ".join(headers[i].ljust(widths[i]) for i in range(len(headers))) + " |")
    border()
    print("| " + " | ".join(str(row[i]).ljust(widths[i]) for i in range(len(row))) + " |")
    border()

instance = input("Enter current EC2 instance (example: t2.large): ")
cpu = int(input("Enter CPU utilization (%): ").replace("%",""))

status, rec = recommend_instance(instance, cpu)

headers = ["Serial No.", "Current EC2", "Current CPU", "Status", "Recommended EC2"]
row = ["1", instance, str(cpu)+"%", status, rec]

print_table(headers, row)
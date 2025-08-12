import  csv


class Tasks:
    tasks_list = {}

    def __init__(self, task_name, task_explanation, task_priority):
        self.task_name = task_name
        self.task_explanation = task_explanation
        self.priority = task_priority
        Tasks.tasks_list[self.task_name] = {}
        Tasks.tasks_list[self.task_name]["explanation"] = self.task_explanation
        Tasks.tasks_list[self.task_name]["priority"] = self.priority

    def __del__(self):
        Tasks.tasks_list.pop(self.task_name)

    def show_tasks():
        for name, details in Tasks.tasks_list.items():
            print(f"name task :{name}")
            for key, value in details.items():
                print(f"   {key}: {value}")

    def export_tasks():
        with open("Tasks.csv", mode="w", newline="") as myfile:
            csv_data = csv.writer(myfile)
            csv_data.writerow(["task name", "task_explanation", "task_priority"])
            for name, details in Tasks.tasks_list.items():
                explanation = details.get("explanation")
                priority = details.get("priority")
                csv_data.writerow([name, explanation, priority])

    def import_tasks(file_name):
        with open(file_name, mode="r") as myfile2:
            csv_data2 = csv.reader(myfile2)
            csv_data2 = list(csv_data2)
            for index, task in enumerate(csv_data2):
                if index == 0:
                    continue
                Tasks.tasks_list[task[0]] = {}
                name = task[0]
                explanation = task[1]
                priority = task[2]
                Tasks.tasks_list[name]["explanation"] = explanation
                Tasks.tasks_list[name]["priority"] = priority

        def reset_ToDoList():
            Tasks.tasks_list.clear()

task1 = Tasks("do the dishes", "clean up the kitchen", "high")
task2 = Tasks("do homeworks", "do the highschool homework", "low")
task3 = Tasks("make the bed", "do the choes", "meduim")
Tasks.import_tasks("Import_tasks.csv")
del task1
Tasks.show_tasks()

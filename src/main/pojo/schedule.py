import pandas as pd


class Schedule:
    def __init__(self):
        self.schedule = pd.read_excel('../../../data/schedule.xlsx', header=0, index_col=0)

    def get_schedule(self):
        return self.schedule

    def save_schedule(self):
        self.schedule.to_excel('../../../data/schedule.xlsx')


if __name__ == '__main__':
    schedule = Schedule()
    schedule.get_schedule()
    schedule.save_schedule()

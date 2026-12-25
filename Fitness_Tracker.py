from dateutil import parser

class Workout():
    cal_per_hr = 200
    
    def __init__(self, start, end, calories=None):
        self.start, self.end = parser.parse(start), parser.parse(end)
        self.calories = calories
        self.icon = "🏋️‍♂️"
        self.kind = "Workout"
        
    def __str__(self):
        width = 20
        retstr = f"|{'-'*width}|\n"
        retstr += f"|{' '*width}|\n"
        iconlen = 0
        retstr += f"|{self.icon}{' '*(width-3)}|\n"
        retstr += f"|{self.kind}{' '*(width-len(self.kind)-1)}|\n"
        retstr += f"|{' '*width}|\n"
        duration_str = str(self.get_duration())
        retstr += f"| {duration_str}{' '*(width-len(duration_str)-1)}|\n"
        cal_str = f"{self.get_calories():.0f}"
        retstr += f"| {cal_str} Calories{' '*(width-len(cal_str)-11)}|\n"
        retstr += f"|{' '*width}|\n"
        retstr += f"|{'-'*width}|\n"
        
        
    def get_duration(self):
        return self.end - self.start    
        
    def get_calories(self):
        if self.calories==None:
            return Workout.cal_per_hr * ((self.end - self.start).total_seconds() / 3600)
        else:
            return self.calories
    
    def get_start(self):
        return self.start
    
    def get_end(self):
        return self.end
    
    def set_calories(self, calories):
        self.calories = calories
        
    def set_start(self, start):
        self.start = start
        
    def set_end(self, end):
        self.end = end 
        
class RunWorkout(Workout):
    def __init__(self, start, end, elev=0, calories=None):
        super().__init__(start, end, calories)
        self.icon = "🏃‍♂️"
        self.kind = "Run"
        self.elev = elev
        
    def get_elev(self):
        return self.elev
    
    def set_elev(self, elev):
        self.elev = elev
        

my_workout = Workout("2023-06-01 10:00:00", "2023-06-01 11:00:00", 500)
print(my_workout)
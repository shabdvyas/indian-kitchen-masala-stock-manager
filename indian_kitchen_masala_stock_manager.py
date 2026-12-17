"""Masala stock manager."""
class Spice:
    def __init__(self,name,grams,daily_g,price_per_100g):
        self.name,self.grams,self.daily,self.price=name,grams,daily_g,price_per_100g
    @property
    def days_left(self): return self.grams/self.daily if self.daily else 999
    def refill_cost(self,target_days=60):
        need=max(0,target_days*self.daily-self.grams)
        return need,need/100*self.price
SPICES=[Spice("Turmeric",180,4,60),Spice("Red chilli powder",90,5,80),
Spice("Coriander powder",220,6,55),Spice("Garam masala",45,2,180),
Spice("Cumin seeds",120,3,90),Spice("Mustard seeds",80,2,50),
Spice("Hing",15,0.3,900),Spice("Black pepper",60,1.5,220)]
def main():
    print(f"{'Spice':<20}{'Stock':>7}{'Days left':>11}  Status")
    total=0
    for s in sorted(SPICES,key=lambda x:x.days_left):
        status="REFILL NOW" if s.days_left<20 else "watch" if s.days_left<40 else "ok"
        need,cost=s.refill_cost(); total+=cost
        print(f"{s.name:<20}{s.grams:>6}g{s.days_left:>10.0f}  {status}")
        if need>0: print(f"   -> buy {need:.0f}g (~Rs.{cost:.0f}) for 60 days")
    print(f"\nEstimated refill bill: Rs.{total:.0f}")
    print("Store spices away from stove heat to keep aroma longer.")
if __name__=="__main__": main()

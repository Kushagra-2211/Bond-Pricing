#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Feb  2 08:37:38 2026

@author: kush
"""

import pandas as pd
import numpy as np
from scipy.optimize import newton

#%%
def bond_calculator(c,FV,y,n):
    PV = 0
    for i in range(1,n+1):
        PV += c/((1+y)**i)
    PVFV = FV/((1+y)**n) 
    return PV+PVFV
#%%
P = bond_calculator(5, 100, 0.06, 3)
round(P,2)
#%%
def YTM_cal(FV,PV,c,tm,f):
    cp = (c*FV)/(100*f)
    t = tm*f

    def func(y):
        PV0 = 0
        for i in range(1,t+1):
            PV0 += (cp/(1 + y/f)**i)
        price = PV0 + (FV/(1+y/f)**t)
        return price - PV
    ytm = newton(func, 0.06)
    return round(ytm,5)
#%%
YTM = YTM_cal(100, 95, 6, 10, 2)
YTM
#%% Macaulay Duration
def mac_dur(FV,c,T,y,f):
    table = []
    CP = (FV*c)/(100*f)
    T = T*f
    for t in range(1,T+1):
        CF = CP if t<T else (CP + FV)
        DF = 1/(1+y/f)**t
        DTF = DF * t
        DCF = DF * CF
        TDCF = DTF * CF
        table.append([t,CF,DF,DTF,DCF,TDCF])
    bond_data = pd.DataFrame(table, columns=["t","CF","DF","DTF","DCF","TDCF"])
    return bond_data, bond_data["DCF"].sum(), bond_data["TDCF"].sum()/(bond_data["DCF"].sum()*f)
#%% Method 1
bond,PV_bond,MacaulayD = mac_dur(100, 9, 4, 0.1, 1) 
print(bond)
print("Bond Price : {}".format(PV_bond))
print("Macaulay Duration : {}".format(MacaulayD))
#%% Method 2
def bond_table(FV,c,T,y,f):
    bond,PV_bond,MacaulayD = mac_dur(FV,c,T,y,f)
    print(bond)
    print("Bond Price : {}".format(PV_bond))
    print("Macaulay Duration : {}".format(MacaulayD))
    return bond,PV_bond,MacaulayD
#%%
bond,PV_bond,MacaulayD = bond_table(100, 9, 4, 0.1, 1) 
#%%
#
#
#

path = "/Users/kush/Documents/Personal/Kings Sem 2/FE/Lecture 1/lecture_fixed_income/spyweeklyclose.xlsx"
SPY_weekly_close = pd.read_excel(path,parse_dates=True,index_col="Date")
SPY_weekly_close
#%%
SPY_weekly_return = SPY_weekly_close.pct_change(1)
#%%
SPY_weekly_return.fillna(0, inplace= True)
#%%
window_weeks = int(260/5)
rolling_vol = SPY_weekly_return.rolling(window_weeks).std()*np.sqrt(window_weeks)
print(rolling_vol.tail())
#%%
df1 = pd.merge(SPY_weekly_close,rolling_vol,on="Date")
#%%
df1.rename(columns={"SPY_x":"Weekly_close","SPY_y":"Rolling_260d_vol"},inplace=True)


        
        
        
        


























































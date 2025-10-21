#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np


# In[2]:


df=pd.read_csv("/Users/pritamsaha/Downloads/financials.csv")
df


# In[3]:


df.interpolate(limit=8) # fillup the black space limit wise


# In[4]:


df.interpolate(limit=1,limit_direction = 'both') # black space fillup by backward data


# In[9]:


df.interpolate(limit=1,limit_direction='backward')


# In[6]:


df.interpolate(limit_area = 'Inside') # iNSIDE NULL VALUE ARE FILL UP


# In[7]:


df.interpolate(limit_area = 'outside') # OUTSIDE NULL VALUE ARE FILL UP


# In[10]:


df.interpolate(inplace=True) # fill all (integer/float) black space existing in dataframe
df


# In[ ]:





# In[ ]:





# In[ ]:





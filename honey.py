import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('honey.csv')
df['Value'] = df['Value'].str.replace(',', '') 
df['Value'] = pd.to_numeric(df['Value'], errors='coerce')
df.dropna(subset=['Value'], inplace=True)

unique_states = df['State'].unique()

# thresholds for dividing states (adjust these based on your first print results)
# these are estimates: large > 5M, medium > 1M, small < 1M
large_producers = []
mid_producers = []
small_producers = []

for state in unique_states:
    state_total = df[df['State'] == state]['Value'].sum()
    
    # logic to categorize states
    if state_total > 5000000:
        large_producers.append(state)
    elif state_total > 1000000:
        mid_producers.append(state)
    else:
        small_producers.append(state)

# function to create the plots to avoid repeating code
def plot_state_group(state_list, title):
    plt.figure(figsize=(10, 6))
    for state in state_list:
        state_data = df[df['State'] == state].groupby('Year')['Value'].sum()
        plt.plot(state_data.keys(), state_data.values, label=state)
    
    plt.title(title)
    plt.xlabel('year')
    plt.ylabel('production')
    plt.legend(loc='upper left', bbox_to_anchor=(1, 1), fontsize='x-small')
    plt.tight_layout()
    plt.show()

# 19. generate the three separate graphs
plot_state_group(large_producers, 'large honey producers')
plot_state_group(mid_producers, 'mid-level honey producers')
plot_state_group(small_producers, 'small honey producers')
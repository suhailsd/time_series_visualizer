import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Read data
df = pd.read_csv("fcc-forum-pageviews.csv", parse_dates=['date'], index_col='date')
print(df.head())

# Remove outliers (only keep middle 95% of data)
low = df['value'].quantile(0.025)
high = df['value'].quantile(0.975)   # ✅ Fixed: should be 0.975, not 0.0975
df = df[(df['value'] >= low) & (df['value'] <= high)]
print(df.head())

# ------------------ LINE PLOT ------------------
def draw_line_plot():
    fig, ax = plt.subplots(figsize=(14, 5))
    ax.plot(df.index, df['value'], color='cyan', linewidth=2)
    ax.set_title("Page Views 5/2016–12/2019")   
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")
    plt.tight_layout()
    return fig

draw_line_plot()
plt.show()

# ------------------ BAR PLOT ------------------
def draw_bar_plot():
    df_bar = df.copy()
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month_name()   #  lowercase 'month_name'

    # Group by year and month
    df_grouped = df_bar.groupby(['year', 'month'])['value'].mean().unstack()

    # Create bar plot
    fig = df_grouped.plot(kind='bar', figsize=(10, 6)).figure   # figure to get Figure object
    plt.title("Average Page Views per Month")                   # Title fixed
    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(title="Months")
    plt.tight_layout()
    return fig

draw_bar_plot()
plt.show()
def draw_box_plot():
    # Prepare data
    df_box = df.copy().reset_index() 
    df_box['year'] = df_box['date'].dt.year
    df_box['month'] = df_box['date'].dt.strftime('%b')
    df_box['month_num'] = df_box['date'].dt.month
    df_box = df_box.sort_values('month_num')

    # Draw plots
    fig, axes = plt.subplots(1, 2, figsize=(15,5))

    sns.boxplot(x='year', y='value', data=df_box, ax=axes[0])
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')

    sns.boxplot(x='month', y='value', data=df_box, ax=axes[1])
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    plt.tight_layout()
    return fig
draw_box_plot()
plt.show()



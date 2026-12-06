import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Import and clean the data
df = pd.read_csv(
    'fcc-forum-pageviews.csv',
    parse_dates=['date'],
    index_col='date'
)

# Filter out the top and bottom 2.5% of page views
df = df[
    (df['value'] >= df['value'].quantile(0.025)) &
    (df['value'] <= df['value'].quantile(0.975))
]


def draw_line_plot():
    # Create a copy of the data
    df_line = df.copy()

    # Draw the line plot
    fig, ax = plt.subplots(figsize=(15, 5))

    ax.plot(
        df_line.index,
        df_line['value'],
        color='red'
    )

    # Set title and labels
    ax.set_title(
        'Daily freeCodeCamp Forum Page Views 5/2016-12/2019'
    )
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    # Save and return figure
    fig.savefig('line_plot.png')

    return fig


def draw_bar_plot():
    # Copy and prepare data
    df_bar = df.copy()

    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month

    # Group by year and month
    df_bar = (
        df_bar.groupby(['year', 'month'])['value']
        .mean()
        .unstack()
    )

    # Draw bar plot
    fig = df_bar.plot(
        kind='bar',
        figsize=(10, 6)
    ).figure

    ax = fig.axes[0]

    # Set labels
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')

    # Set month legend
    ax.legend(
        [
            'January', 'February', 'March',
            'April', 'May', 'June',
            'July', 'August', 'September',
            'October', 'November', 'December'
        ],
        title='Months'
    )

    # Save and return figure
    fig.savefig('bar_plot.png')

    return fig


def draw_box_plot():
    # Copy and prepare data
    df_box = df.copy()

    df_box.reset_index(inplace=True)

    df_box['year'] = df_box['date'].dt.year
    df_box['month'] = df_box['date'].dt.strftime('%b')

    # Create month order
    month_order = [
        'Jan', 'Feb', 'Mar', 'Apr',
        'May', 'Jun', 'Jul', 'Aug',
        'Sep', 'Oct', 'Nov', 'Dec'
    ]

    # Create figure and axes
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

    # Year-wise box plot
    sns.boxplot(
        data=df_box,
        x='year',
        y='value',
        ax=ax1
    )

    ax1.set_title('Year-wise Box Plot (Trend)')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Page Views')

    # Month-wise box plot
    sns.boxplot(
        data=df_box,
        x='month',
        y='value',
        order=month_order,
        ax=ax2
    )

    ax2.set_title('Month-wise Box Plot (Seasonality)')
    ax2.set_xlabel('Month')
    ax2.set_ylabel('Page Views')

    # Save and return figure
    fig.savefig('box_plot.png')

    return fig
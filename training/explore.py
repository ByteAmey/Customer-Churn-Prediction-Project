import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def plot_histogram(df, column_name):
    plt.figure(figsize=(12, 3))
    sns.histplot(df[column_name], kde=True)
    plt.title(f'Distribution of {column_name}')
    plt.axvline(df[column_name].mean(), color='red', label='Mean')
    plt.axvline(df[column_name].median(), color='blue', label='Median')
    plt.legend()
    plt.show()


def plot_boxplot(df, column_name):
    plt.figure(figsize=(5, 5))
    sns.boxplot(df[column_name])
    plt.title(f'Distribution of {column_name}')
    plt.ylabel(column_name)
    plt.show()


def main():
    df = pd.read_csv('data/Churn_Modelling.csv')
    print(df.head())
    print(df.shape)
    df.info()

    df = df.drop(columns=['RowNumber', 'CustomerId', 'Surname'])

    numerical_cols = ['CreditScore', 'Age', 'Tenure', 'Balance',
                      'NumOfProducts', 'EstimatedSalary']

    for col in df.columns:
        if col not in numerical_cols:
            print(col, df[col].unique())
            print('-' * 50)

    print(df.isnull().sum())
    print(df['Exited'].value_counts())
    print(df.describe())

    for col in numerical_cols:
        plot_histogram(df, col)

    for col in numerical_cols:
        plot_boxplot(df, col)

    for outliers in (df[df['CreditScore'] <= 300], df[df['NumOfProducts'] > 3.5]):
        print(len(outliers))
        print(outliers)

    plt.figure(figsize=(10, 5))
    sns.heatmap(df[['Tenure', 'Balance', 'EstimatedSalary']].corr(),
                annot=True, cmap='coolwarm', fmt='.2f')
    plt.title('Correlation Heatmap')
    plt.show()

    for col in df.select_dtypes(exclude='number').columns:
        plt.figure(figsize=(12, 3))
        sns.countplot(x=df[col])
        plt.title(f'CountPlot of {col}')
        plt.show()


if __name__ == '__main__':
    main()

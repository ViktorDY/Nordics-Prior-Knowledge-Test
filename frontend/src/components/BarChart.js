import React from 'react';
import { Bar } from 'react-chartjs-2';
import { Chart as ChartJS, BarElement, CategoryScale, LinearScale, Tooltip, Legend, Title } from 'chart.js';

// Register necessary components for Chart.js
ChartJS.register(BarElement, CategoryScale, LinearScale, Tooltip, Legend, Title);

// this is just copy pasted from ChatGPT

const BarChart = ({ labels, dataValues, comparisonValues = null }) => {
    // Chart.js data format
    const data = {
        labels: labels, // Labels for the bar chart (x-axis)
        datasets: [
            {
                label: 'Filter 1',
                data: dataValues, // Data values for the bar chart
                backgroundColor: 'rgba(75, 192, 192, 0.5)', // Bar fill color
                borderColor: 'rgba(75, 192, 192, 1)', // Bar border color
                borderWidth: 1,
            },
        ],
    };

    // Add comparison dataset if provided
    if (comparisonValues) {
        data.datasets.push({
            label: 'Filter 2',
            data: comparisonValues, // Data values for the comparison dataset
            backgroundColor: 'rgba(153, 102, 255, 0.3)', // Bar fill color for comparison
            borderColor: 'rgba(153, 102, 255, 1)', // Bar border color for comparison
            borderWidth: 1,
        });
    }

    const options = {
        plugins: {
            title: {
                display: true,
                text: comparisonValues ? 'Sammenligning av resultater' : 'Resultater',
                font: {
                    size: 18,
                },
                padding: {
                    top: 10,
                    bottom: 30,
                },
            },
            legend: {
                display: true, // Display the legend for datasets
                position: 'top',
            },
        },
        responsive: true,
        scales: {
            x: {
                title: {
                    display: true,
                    text: 'Programmeringskonsept',
                },
            },
            y: {
                beginAtZero: true,
                title: {
                    display: true,
                    text: 'Prosent riktige svar', // Y-axis title with % sign
                },
                ticks: {
                    callback: function(value) {
                        return `${value}%`; // Add '%' to the axis values on the Y-axis
                    },
                },
            },
        },
    };

    return (
        <div className="chart-container" style={{ height: '400px', width: '600px' }}>
            <Bar data={data} options={options} />
        </div>
    );
};

export default BarChart;
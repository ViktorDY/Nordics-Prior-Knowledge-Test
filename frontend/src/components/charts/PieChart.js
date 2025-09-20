import React from 'react'; 
import { Pie } from 'react-chartjs-2';
import { Chart as ChartJS, ArcElement, Tooltip, Legend, Title } from 'chart.js';
import ChartDataLabels from 'chartjs-plugin-datalabels';


// Register necessary components for Chart.js
ChartJS.register(ArcElement, Tooltip, Legend, Title);
 
// from CHATGPT lol
const PieChart = ({ title, labels, dataValues, filterLabel }) => {

    // Chart.js data format for the pie chart
    const data = {

       
        labels: labels, // Labels for the pie chart segments
        datasets: [
            {
                
                data: dataValues, // Data for each segment
                backgroundColor: [
                    
                    "rgba(245, 146, 27, 0.6)",
                    "rgba(0, 102, 204, 0.6)",
                    "rgba(99, 153, 61, 0.6)",
                    "rgba(192, 57, 43, 0.6)"
                ],
                borderColor: [
                   
                    "rgba(245, 146, 27, 1)",
                    "rgba(0, 102, 204, 1)",
                    "rgba(99, 153, 61, 1)",
                    "rgba(192, 57, 43, 1)"
                ],
                borderWidth: 1,
            },
        ],
    };

    const options = {
        plugins: {
            title: {
                display: true,
                text: title,
                font: {
                    size: 24,
                    weight:'bold'
                },
                padding: {
                    top: 10,
                    bottom: 30,
                },
            },
            legend: {
                display: true,
                position: 'top',
            },
            tooltip: {
                callbacks: {
                    // Customize the tooltip label to include the "Students (%)"
                    label: function (context) {
                        let label = context.label || '';
                        let value = context.raw || 0;
                        return `${filterLabel} | Students (%): ${value}`;
                    }
                }
            },
            
        },
       
        responsive: true,
       
    };

    return (
        <Pie style = {{ height: '100%', width:'100%'}} data={data} options={options} />
    );
};

export default PieChart;
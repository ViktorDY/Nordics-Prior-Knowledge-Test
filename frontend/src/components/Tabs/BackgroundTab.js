import React from 'react';
import './Filter.css'; // import CSS file for styling
import Histogram from '../charts/Histogram';  // import histogram component

function BackgroundTab() {
    // example data
    const binCenters = ['0-10%', '10-20%', '20-30%', '30-40%', '40-50%', '50-60%', '60-70%', '70-80%', '80-90%', '90-100%'];
    const bins = [5, 10, 15, 25, 30, 20, 15, 10, 5, 3];

    return (
        <div id="background" className="tab-content active">
            <div>
                <Histogram
                    title="Histogram over resultater"
                    binCenters={binCenters}
                    bins={bins}
                />
            </div>
            <div className="filter-options">
                <label htmlFor="background-year">Year:</label>
                <select id="background-year">
                    <option value="empty">Select</option>
                    <option value="before2023">Before 2023</option>
                    <option value="2023">2023</option>
                    <option value="2024">2024</option>
                </select>

                <label htmlFor="background-math">Math course:</label>
                <select id="background-math">
                    <option value="empty">Select</option>
                    <option value="math-1">2P</option>
                    <option value="math-2">S1</option>
                    <option value="math-3">S2</option>
                    <option value="math-4">R1</option>
                    <option value="math-5">R2</option>
                </select>

                <label htmlFor="background-prog">Elective course:</label>
                <select id="background-prog">
                    <option value="empty">Select</option>
                    <option value="prog1">IT 1</option>
                    <option value="prog2">IT 2</option>
                </select>
            </div>
        </div>
    );
}
export default BackgroundTab;

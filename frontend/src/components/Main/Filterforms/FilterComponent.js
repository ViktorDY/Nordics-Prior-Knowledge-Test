import React, { useEffect, useState } from 'react';
import FilterForm from './FilterForm'; // Import your FilterForm component
import Histogram from '../../charts/Histogram'; // Import your Histogram component

import BarChart from '../../charts/BarChart';
import StatsComponent from './StatsComponent';
import { Switch, Button, Modal } from 'antd';

import PieChart from '../../charts/PieChart';
import UnderlinedNavBar from './UnderlinedNavBar';

import '../../Tabs/TabSection.css';
import '../../charts/Chart.css';
import './Filter.css';

import ErrorModal from './ErrorModal';
import { MODAL_VISIBLE_MS } from './ErrorModal'
import ResultsInfo from './ResultsInfo';

import CountryAndYearForm from './CountryAndYearForm';

const COLORS = {
  filter1: 'rgba(43, 103, 119, 1)',
  filter2: "rgba(222, 126, 0, 0.7)"
};




// Handles the compare switch logic
const handleCompareSwitch = (setShowCompare, setFilter2Results) => (checked) => {
  setShowCompare(checked);
  /*
  if (!checked) {
    setFilter2Results(
      {
        'general':null,
        'topic': null,
        'background':null,
        'chartLabel':null
      }

    ); // Reset filter 2 results if unchecked
  }
    */
};


// Renders a column containing a FilterForm and the corresponding filter results
const RenderFilterColumn = (setErrorMessage, results, setResults, formName, country, year, color, show) => {

  return (
    <div className={'formfilter-visibility-wrapper' + (show ? ' show' : ' hide')}>
      <div className='filter-form-container'>
        {results && results.general && !results.general.error_message && (
          <div>
            <StatsComponent
              color={color}
              meanScore={results.general.stats.mean}
              numStudents={results.general.stats.num_students}

            />
          </div>
        )}
        <div className='filter-form'>
          <FilterForm
            setErrorMessage={setErrorMessage}
            country={country}
            year={year}
            setResults={setResults}
            formName={formName}


            color={color}

          />
        </div>
      </div>
    </div>
  );
};

// renders a histogram or bar chart with one set of data values
const renderSingleChart = (resultsData, chartLabel, filterColor) => {
  if (!resultsData) return;

  const chartType = resultsData.chart_data.chart_type

  console.log(chartType);

  if (chartType === 'histogram') {
    return (
      <Histogram
        binCenters={resultsData.chart_data.x}
        bins={resultsData.chart_data.y}
        filterLabel={chartLabel}
        color={filterColor}
        title={resultsData.chart_data.title}
        xAxisTitle={resultsData.chart_data.x_label}
        yAxisTitle={resultsData.chart_data.y_label}

      />
    );
  }
  else if (chartType === 'bar') {
    return (
      <BarChart
        binCenters={resultsData.chart_data.x}
        bins={resultsData.chart_data.y}

        filterLabel={chartLabel}

        color={filterColor}

        title={resultsData.chart_data.title}
        xAxisTitle={resultsData.chart_data.x_label}
        yAxisTitle={resultsData.chart_data.y_label}

      />
    );
  }
};

// renders histogram or bar chart with two sets of data values
const renderComparisonChart = (filter1Results, filter2Results, filter1Color, filter2Color, filter1ChartLabel, filter2ChartLabel) => {
  if (!filter1Results || !filter2Results) return;

  const chartType = filter1Results.chart_data.chart_type


  if (chartType === 'histogram') {
    return (
      <Histogram
        binCenters={filter1Results.chart_data.x}
        bins={filter1Results.chart_data.y}
        comparisonBins={filter2Results.chart_data.y}
        filterLabel={filter1ChartLabel}
        comparisonFilterLabel={filter2ChartLabel}
        color={filter1Color}
        comparisonColor={filter2Color}
        title={filter1Results.chart_data.title}
        xAxisTitle={filter1Results.chart_data.x_label}
        yAxisTitle={filter1Results.chart_data.y_label}
      />
    );
  }
  else if (chartType === 'bar') {
    return (
      <BarChart
        binCenters={filter1Results.chart_data.x}
        bins={filter1Results.chart_data.y}
        comparisonBins={filter2Results.chart_data.y}
        filterLabel={filter1ChartLabel}
        comparisonFilterLabel={filter2ChartLabel}
        color={filter1Color}
        comparisonColor={filter2Color}
        title={filter1Results.chart_data.title}
        xAxisTitle={filter1Results.chart_data.x_label}
        yAxisTitle={filter1Results.chart_data.y_label}
      />
    );
  }


};

//mod(a,b) but always returns a value between 0 and b
function loopval(a, b) {
  return a - Math.floor(a / b) * b;
}

// renders a list of charts as a slideshow with arrows to go to the next slide
const renderBackroundInfoChart = (results, chartLabel, currentindex, setIndex) => {
  if (!results) return null;
  let keyLength = Object.keys(results).length;
  let index = loopval(currentindex, keyLength);
  let filter = Object.keys(results)[index];

  const labels = results[filter].x;
  const data = results[filter].y;
  const chartTitle = results[filter].title;
  const chartType = results[filter].chart_type;
  const xAxisLabel = results[filter].x_label;
  const yAxisLabel = results[filter].y_label;

  return (
    <div>
      <div className={'background-chart' + (chartType == 'pie' ? ' pie' : '')}>
        {chartType === 'bar' ? (
          <BarChart binCenters={labels} filterLabel={chartLabel} bins={data} title={chartTitle} xAxisTitle={xAxisLabel} yAxisTitle={yAxisLabel} color={COLORS['filter1']} />
        ) : (
          <PieChart labels={labels} dataValues={data} title={chartTitle} filterLabel={chartLabel} />
        )}
      </div>

      <div className='background-tab'>
        <div className="slide-arrow-btn" onClick={() => { setIndex((prev) => (prev - 1)) }}><i className="arrow left"></i></div>
        <p style={{ margin: '0 10px' }}>
          {index + 1} of {keyLength}
        </p>
        <div className="slide-arrow-btn" onClick={() => { setIndex((prev) => (prev + 1)) }}><i className="arrow right"></i></div>
      </div>
    </div>
  );
};

// Main FilterComponent
const FilterComponent = () => {


  const [errorMessage, setErrorMessage] = useState(null);

  const [filter1Results, setFilter1Results] = useState({
    'general': null,
    'topic': null,
    'background': null,
    'chartLabel': null
  });
  const [filter2Results, setFilter2Results] = useState({
    'general': null,
    'topic': null,
    'background': null,
    'chartLabel': null
  }
  );



  const [country, setCountry] = useState('Norway');
  const [year, setYear] = useState(2024);

  // booleans for the switch
  const [showCompare, setShowCompare] = useState(false);
  const [activeTab, setActiveTab] = useState(0); // the index used for the navbar
  const [bgInfoIndex, setBgInfoIndex] = useState(0); // the index used for the background info slides
  const [canCompare, setCanCompare] = useState(true);



  // handling error and error duration for when there are too few students to show
  useEffect(() => {
    if (errorMessage) {
      const timer = setTimeout(() => setErrorMessage(null), MODAL_VISIBLE_MS + 500); 
      return () => clearTimeout(timer);
    }
  }, [errorMessage]);


  // for setting canCompare
  useEffect(() => {
    setCanCompare(activeTab != 2);
  }, [activeTab]);

  return (

    <>
      {errorMessage && <ErrorModal message={errorMessage} />}
      <div className='country-form-container'>
        <div className='test-info'>
          <h3>Test Results <ResultsInfo /></h3>
          <p>
            Student test scores based on educational background.<br></br>
          </p>
        </div>
        <CountryAndYearForm setYear={setYear} setCountry={setCountry} />
      </div>




      {/*<CountryAndYearForm setYear={setYear} setCountry = {setCountry} />*/}


      <div className='filter-container'>

        <div className="filter-column">
          {RenderFilterColumn(setErrorMessage, filter1Results, setFilter1Results, 'Filter 1', country, year, COLORS['filter1'], true)}
          {RenderFilterColumn(setErrorMessage, filter2Results, setFilter2Results, 'Filter 2', country, year, COLORS['filter2'], (canCompare && showCompare))}
        </div>
        <div className='filter-chart'>

          <div className="tab-navigation">
            <span>Compare</span>
            <Switch
              disabled={!canCompare}
              checked={showCompare}
              onChange={handleCompareSwitch(setShowCompare, setFilter2Results)}
            />
          </div>
          <UnderlinedNavBar tabs={["Student Scores", "Topic Scores", "Background Info"]} onTabChange={(prev, current) => { setActiveTab(current) }}></UnderlinedNavBar>
          <div className='chart-canvas-wrapper'>
            {/*Show comparison chart of student score */}
            {(activeTab === 0) && showCompare && renderComparisonChart(
              filter1Results.general,
              filter2Results.general,
              COLORS['filter1'],
              COLORS['filter2'],
              filter1Results.chartLabel,
              filter2Results.chartLabel
            )
            }
            {/*Show single chart of student score */}
            {(activeTab === 0) && !showCompare && renderSingleChart(
              filter1Results.general,
              filter1Results.chartLabel,
              COLORS['filter1']

            )}
            {/*Show comparison chart of topic results */}
            {(activeTab === 1) && showCompare && renderComparisonChart(
              filter1Results.topic,
              filter2Results.topic,
              COLORS['filter1'],
              COLORS['filter2'],
              filter1Results.chartLabel,
              filter2Results.chartLabel,
            )}
            {/*Show single chart of topic results */}
            {(activeTab === 1) && !showCompare && renderSingleChart(
              filter1Results.topic,
              filter1Results.chartLabel,
              COLORS['filter1'])}
            {/*Show chart of background info*/}
            {(activeTab === 2) && renderBackroundInfoChart(filter1Results.background, filter1Results.chartLabel, bgInfoIndex, setBgInfoIndex)}
          </div>
        </div>
      </div>
    </>
  );
};

export default FilterComponent;
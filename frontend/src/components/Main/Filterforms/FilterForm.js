import React, { useState, useEffect } from 'react';
import { Form, Select, Button, Space, Modal } from 'antd';
import axios from 'axios';
import qs from 'qs';
import './Filter.css'
import ErrorModal from './ErrorModal';
const { Option } = Select;

/**
 * Renders the values for the forms
 *
 * @param {Array} values - An array of values to be used as the content and value for each Option.
 * @returns {JSX.Element[]} An array of Option components, each with a unique key and corresponding value.
 */
const renderOptions = (filter) => {
  const values = filter.values;
  return [
    <Option key="blank" value={''}>
      --
    </Option>,
    values.map((value, index) => (
      <Option key={index} value={value}>
        {value}
      </Option>

      
    )),
  ];
};



const api = axios.create({
  baseURL: 'http://127.0.0.1:8000',
  headers: {
    'Content-Type': 'application/json',
  },
});

// a helper function for returning api response
const fetchApiData = async (endpoint, filterParams) => {
  try {
    const response = await api.get(endpoint, {
      params: filterParams,
      paramsSerializer: (params) => qs.stringify(params, { arrayFormat: 'repeat' }),
    })
      
    return response.data;
  } catch (error) {
    console.error(`Error fetching data from ${endpoint}: `, error);
    throw error;
  }
};


/**
 * Renders a dynamic form with filtering options fetched from the API. 
 * Handles filter changes to update results and includes features like resetting fields and displaying custom labels for charts.
 *
 * @component
 * @param {Function} setErrorMessage - Callback to display error messages.
 * @param {string} country - The selected country filter.
 * @param {string} year - The selected year filter.
 * @param {Function} setResults - Callback to update application results state.
 * @param {string} color - Background color for the reset button.
 * @param {string} formName - Name identifier for the form.
 */
const FilterForm = ({ setErrorMessage,country, year, setResults, color, formName }) => {
  const [formOptions, setFormOptions] = useState({});
  const [form] = Form.useForm();
  const [previousFormValues, setPreviousFormValues] = useState({});

  // Fetch form options and initial data when page is refreshed or country or year is changed
  useEffect(() => {
    const fetchFormValues = async () => {
      try {
        const formInfo = await fetchApiData('/api/form_data/', {'country':country, 'year':year})
        setFormOptions(formInfo)
        form.resetFields();

        let startFilters = {
          'country': country,
          'year':year
        }
        // if only 1 option in form values, set it as default
        Object.entries(formInfo).forEach(([key,v]) => {
          if(formInfo[key].values.length === 1) {
            startFilters[key] = formInfo[key].values[0];
            form.setFieldsValue({ [key]: [formInfo[key].values[0]] });
          }
        });
        
        fetchResults(startFilters);
        
      } catch (error) {
        console.error('Error fetching form data:', error);
      }
    };
   
    fetchFormValues();

    
  
  }, [country,year]);

  /**
 * Fetches and processes data for charts and results based on filter parameters.
 *
 * @async
 * @function fetchResults
 * @param {Object} filterParams - Filters for API requests (e.g., year, country, etc.).


 * @description
 * - Fetches data from three APIs in parallel.
 * - Resets form and shows an error if `generalResults` contains an error message.
 * - Constructs a chart label from `filterParams`, excluding `year` and `country`.
 * - Combines fetched results and chart label into an object for state updates.
 * - Logs errors in case of unexpected failures.

 */
  const fetchResults = async (filterParams) => {
    try {
      const [generalResults, topicResults, backroundInfo] = await Promise.all([
        fetchApiData('/api/general_results/', filterParams),
        fetchApiData('/api/topic_results/', filterParams),
        fetchApiData('/api/background_info/', filterParams),
      ]);
      
      // if error, don't update data, but reset to previous form values
      if (generalResults?.error_message) {
        form.setFieldsValue(previousFormValues);
        setErrorMessage(generalResults.error_message);
        return; 
      }
      
      

      // Don't want year and country displayed on chart
      let chartLabel = Object.fromEntries(
        Object.entries(filterParams)
          .filter(([key, value]) => key !== 'year' && key !== 'country')
          .map(([key, value]) => [
            formOptions[key]?.placeholder || key,  // Use placeholder if available, otherwise use the key
            value
          ])
      );
      // customizing the chart label which is displayed with the chart
      chartLabel = JSON.stringify(chartLabel)
                      .slice(1,-1)
                      .replace(/"/g, '')
                      .replace(/_/g, ' ')
                      .replace(/\[|\]/g, '')
                      .replace(/,/g, ', ')
                      .replace(/:/g, ': ');
      
      
      // default chart label               
      if(!chartLabel) chartLabel = 'All test participants'
      
      const results = {
        general: generalResults,
        topic: topicResults,
        background:backroundInfo,
        chartLabel: chartLabel
      }

      setPreviousFormValues(form.getFieldsValue());
      setResults(results);
    
    } catch (error) {
      console.error('Error fetching data: ', error);
    }
  };


  
  const onValuesChange = async () => {

    let filterParams = form.getFieldValue();

    // reset form field if contains blank value
    Object.entries(filterParams).forEach(([key, value]) => {
      if (!value || (Array.isArray(value) && (value.includes('') || value.length === 0))) {
        form.resetFields([key]);
      }
      // handle None
      if (Array.isArray(value) && value.includes('None') && !value.includes('')) {
        form.setFieldsValue({ [key]: ['None'] });
        }
      });

    filterParams = { ...form.getFieldValue(), year, country };
 
    await fetchResults(filterParams);
  };

  // Reset form and fetch default data
  const handleReset = async () => {
    form.resetFields();
    await fetchResults({country:country, year:year});
  };
 
  return (
    
    <Form
      form={form}
      name={formName}
      onValuesChange={onValuesChange}
      initialValues={{}}
  
    >
      {formOptions &&
        Object.keys(formOptions).map((filterKey, index) => (
          <Form.Item key={index} name={filterKey} hasFeedback >
            {filterKey === 'electives' ? ( // electives requires multiple choice
              <Select placeholder={formOptions[filterKey].placeholder} mode="multiple">
                {renderOptions(formOptions[filterKey])}
              </Select>
            ) : (
              <Select placeholder={formOptions[filterKey].placeholder}>
                {renderOptions(formOptions[filterKey])}
              </Select>
            )}
          </Form.Item>
        ))}

      <Form.Item>
        <Space style={{ display: 'flex', justifyContent: 'center' }}>
          <div htmlType="reset" onClick={handleReset}  className = "reset-button" style={{ backgroundColor:color}}>
            Reset
          </div>
        </Space>
      </Form.Item>
    </Form>
    
  );
};

export default FilterForm;
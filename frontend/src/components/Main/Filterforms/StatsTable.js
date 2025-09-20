import { Table } from 'antd';

// CURRENTLY NOT USED


const StatsTable = ({ color, mean, num_students, stdev }) => {
  // Define the table columns without titles
  const columns = [
    {
      title: '',
      dataIndex: 'label',
      key: 'label',
      render(text, record) {
        return {
          props: {
            style: { background: color }
          },
          children: <div>{text}</div>
        };
      }
    },
    {
      title: '',
      dataIndex: 'value',
      key: 'value',
      width: 110,
      render(text, record) {
        return {
          props: {
            style: { background: color }
          },
          children: <div>{text}</div>
        };
      }
    
    },
  ];

  // Define the data for each row
  const data = [
    {
      key: '1',
      label: 'Number of students',
      value: num_students,
    },
    {
      key: '2',
      label: 'Mean score',
      value: `${mean} / 100`
    },
   
  ];

  return (
    <Table
      columns={columns}
      dataSource={data}
      pagination={false}
      showHeader={false} // Hide the header row completely
      className='stats-info'
     
  
    />
  );
};

export default StatsTable;
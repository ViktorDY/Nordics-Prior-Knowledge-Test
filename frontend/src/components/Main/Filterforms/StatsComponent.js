import './StatsComponent.css'
const StatsComponent = ({color, numStudents, meanScore }) => {
    return (
    <div className='row'>
        <div className='column'>
            
            <span className='header'>Mean score</span>
            <div className='circle' style={{background:color}}>
                <span className='large'>{meanScore}</span>
                <span className='tiny'>of 100</span>
    
            </div>

        </div>
        <div className='column'>
            <span className='header'>Students</span>
            <div className='circle' style={{background:color}}>
            <span className='large'>{numStudents}</span>
        </div>
        
    </div>
    </div>

    );
}

export default StatsComponent;
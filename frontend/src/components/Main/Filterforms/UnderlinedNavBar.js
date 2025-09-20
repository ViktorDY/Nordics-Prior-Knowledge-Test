import { Button } from "antd"
import { useState } from "react"
import '../../Tabs/TabSection.css'

function UnderlinedNavBar({tabs, onTabChange}){
    const [activeIndex, setActiveIndex] = useState(0);

    return <div className="tab-navigation">
        {tabs.map((item,index)=>(
            <div
            className={`tab-button ${index == activeIndex ? 'active' : ''}`} 
            onClick={()=>{
                let previndex = activeIndex;
                if(activeIndex!=index){
                    setActiveIndex(index);
                    onTabChange(previndex,index);
                } 
                }}
                key = {item}>
                {item}
            </div>

        ))}
    </div>
}


export default UnderlinedNavBar
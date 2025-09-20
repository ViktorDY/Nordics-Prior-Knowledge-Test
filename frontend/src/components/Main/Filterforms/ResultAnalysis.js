


function ResultAnalysis({setFormsFunc}){

    return <div className="result-analysis">
        <h2>What do the results mean?</h2>
        <p>
            Comparing the results for students by  
            <a href="#" onClick={(e)=>{e.preventDefault();
                setFormsFunc([{'graduate_year':'Before 2023'},{'graduate_year':'2024'}]);
            }}> graduation year </a>
            there is a clear difference in scores.
        </p>
    </div>;
}


export default ResultAnalysis
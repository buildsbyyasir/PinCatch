import { tools } from "./tools.config";
type Input = Record<string, unknown>;
const num=(input:Input,key:string)=>{const value=Number(input[key]);if(!Number.isFinite(value)||value<0)throw new Error(`${key} must be a non-negative number.`);return value;};
const bool=(input:Input,key:string)=>input[key]===true||input[key]==="true"||input[key]===1;
const clamp=(v:number,min:number,max:number)=>Math.min(max,Math.max(min,v));
const round=(v:number,digits=2)=>Number(v.toFixed(digits));
const pct=(a:number,b:number)=>b===0?0:round(a/b*100,1);
const scale=(input:Input,key:string)=>{const v=num(input,key);if(v<1||v>5)throw new Error(`${key} must be between 1 and 5.`);return v;};
export function runDomainTool(key:string,input:Input){
  if(!tools.some(tool=>tool.key===key))throw new Error("Unknown tool.");
  switch(key){
    case "campaign_performance": {
      const spend=num(input,"spend"); const revenue=num(input,"revenue"); const impressions=num(input,"impressions"); const clicks=num(input,"clicks"); const conversions=num(input,"conversions");
      if(clicks>impressions||conversions>clicks) throw new Error("Clicks cannot exceed impressions and conversions cannot exceed clicks.");
      return {ctrPct:pct(clicks,impressions),costPerClick:clicks?round(spend/clicks):null,conversionRatePct:pct(conversions,clicks),roas:spend?round(revenue/spend,2):null,roiPct:spend?round((revenue-spend)/spend*100):null};
    }
    default: throw new Error("Tool is not implemented.");
  }
}

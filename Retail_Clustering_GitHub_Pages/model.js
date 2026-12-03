/* Fixed K-Means model; same preprocessing as notebook cells 189, 206, 207, 211. */
(function(root){
  function predictCluster(values, model) {
    const x=model.features.map((f,i)=>{
      const v=values[f];
      if(typeof v!=="number" || !Number.isFinite(v) || (model.log_features.includes(f)&&v<0)) throw new Error("Input tidak valid: "+f);
      if(f==='Census_Population' && v<=0) throw new Error('Populasi harus positif.');
      if(f==='Population_Growth_Rate' && v< -100) throw new Error('Pertumbuhan populasi tidak boleh kurang dari -100%.');
      const t=model.log_features.includes(f)?Math.log1p(v):v;
      return (t-model.center[i])/model.scale[i]*Math.sqrt(model.weights[i]);
    });
    const distances=model.centroids.map(c=>Math.sqrt(c.reduce((s,v,i)=>s+(v-x[i])**2,0)));
    if(distances.some(d=>!Number.isFinite(d))) throw new Error('Input di luar rentang numerik.');
    return {cluster:distances.indexOf(Math.min(...distances)),distances};
  }
  const api={predictCluster};if(typeof module!=='undefined')module.exports=api;else root.ClusterModel=api;
})(typeof globalThis!=='undefined'?globalThis:this);

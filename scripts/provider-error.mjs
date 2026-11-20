// Report only classified provider codes; raw responses can contain account data.
export async function providerFailure(response){
 let data;try{data=await response.json();}catch{}
 const detail=data?.detail;
 const code=typeof detail?.status==='string'?detail.status:typeof data?.code==='string'?data.code:'unknown';
 const message=typeof detail?.message==='string'?detail.message:'';
 const text=(code+' '+message).toLowerCase();
 let kind='provider_failure',action='Keep the saved connection and reconcile the retained request before another authorised attempt.';
 if(/quota|credit|allowance|payment|billing|character.limit/.test(text)||response.status===402){kind='allowance';action='Keep the existing connection. Check the key allowance and account credits once; changing a cap, buying credits and retrying each require the applicable approval. A successful voice-read check does not prove generation allowance.';}
 else if(response.status===403||/permission|scope|access.denied/.test(text)){kind='permission';action='Keep the connection. Check Text-to-Speech permission and access to the selected voice; do not create a replacement key automatically.';}
 else if(response.status===401){kind='authentication';action='The saved credential was not accepted. Confirm revocation/expiry before offering official browser reconnection; do not ask for a key in chat.';}
 else if(response.status===429){kind='rate_limit';action='Wait for the provider rate limit; do not rotate credentials or automatically repeat paid requests.';}
 return {kind,http_status:response.status,provider_code:/^[a-zA-Z0-9_.-]{1,80}$/.test(code)?code:'unknown',action,automatic_retry:false};
}
export function failureMessage(f){return `Voice provider ${f.kind} (HTTP ${f.http_status}, ${f.provider_code}). ${f.action} No automatic retry.`;}

export function themeState(preference,systemDark){
 const chosen=['auto','dark','light'].includes(preference)?preference:'auto';
 return {preference:chosen,theme:chosen==='auto'?(systemDark?'dark':'light'):chosen};
}
// Run before CSS is painted; the same resolver is used by the interactive UI.
export const themeBootstrap=`(()=>{let saved;try{saved=localStorage.getItem('theme')}catch{}const state=(${themeState.toString()})(saved,matchMedia('(prefers-color-scheme: dark)').matches);document.documentElement.dataset.themePreference=state.preference;document.documentElement.dataset.theme=state.theme;})();`;

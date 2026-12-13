/**
 * @param {string} s
 * @return {number}
 */
var romanToInt = function(s) {
 let roman = {
        I:1,
        V:5,
        X:10,
        L:50, 
        C:100, 
        D:500,
        M:1000
    } 
    
//    upperRoman = s.upperscase()

 let result=0

   for( let a=0; a < s.length; a++){
    const first = roman[s[a]];
    const second = roman[s[a+1]];

    if ( second > first){
        result -=first      
    } else {
       result += first
    }
   }
   return result;

};
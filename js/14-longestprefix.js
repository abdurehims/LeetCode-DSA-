/**
 * @param {string[]} strs
 * @return {string}
 */
var longestCommonPrefix = function(strs) {
    let result = "";

    for (let i = 0; i < strs[0].length; i++) {
        let letter = strs[0][i];

        for (let word of strs) {
            if (word[i] !== letter) {
                return result;
            }
        }

        result += letter;
    }

    return result;
}

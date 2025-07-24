def mergeAlternately(word1, word2):
    """
    :type word1: str
    :type word2: str
    :rtype: str
    """
    # longest_string=None
    # if len(word1)>len(word2):
    #     longest_string=word1
    #     shortest_string=word2
    #     extra_letters = word1[len(word2):]
    #     equal_letters = word1[:len(word2)]
    # elif len(word2)>len(word1):
    #     longest_string=word2
    #     shortest_string=word1
    #     extra_letters = word2[len(word1):]
    #     equal_letters = word1[:len(word1)]
    # else:
    #     longest_string=word1
    #     extra_letters=""
    #     shortest_string=word2
    # result=""
    # for index in range(len(longest_string)):
    #     result=result+
    # word1 will be largest
    # word2 will be shortest
    result = ""
    if len(word1) > len(word2):
        pass
    elif len(word2) > len(word1):
        word1, word2 = word2, word1
    else:
        word1, word2 = word2, word1
    for i, j in zip(word2, word1[0 : len(word2)]):
        result = result + i
        result = result + j
    return result + word1[len(word2) :]


print(mergeAlternately())

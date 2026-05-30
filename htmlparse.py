# asumiendo que todas las etiquetas cierran y son simétricas
def CheckDOM(strParam: str):
    htmlStrList = list(strParam)
    openingTags: list[str] = []
    closingTags: list[str] = []
    allTags: list[str] = []

    i = 0
    init = 0
    end = 0
    while i < len(htmlStrList):
        if htmlStrList[i] == "<":
            init = i + 1

        if htmlStrList[i] == ">":
            end = i
            tag = strParam[init:end]
            allTags.append(tag)
            if tag.find("/") == -1:
                openingTags.append(tag)
            else:
                closingTags.append(tag)
            init = 0
            end = 0

        i = i + 1

    # double check tag len syntax
    if len(openingTags) != len(closingTags):
        return "false"

    # check tags order to fail fast
    counter = 0
    mid = len(allTags) // 2
    orderedOpeningTags = allTags[:mid]
    orderedClosingTags = allTags[mid:]
    reversedClosingTags = orderedClosingTags[::-1]
    while counter < mid:
        open = orderedOpeningTags[counter]
        close = reversedClosingTags[counter]
        if open.find("/") != -1 or close.find("/") == -1:
            return "false"
        counter = counter + 1

    # check tag almost correctness
    reversedOrderedClosingTags = closingTags[::-1]
    occurrences = 0
    firstWrongTag = ""
    for index, x in enumerate(openingTags):
        if index >= len(reversedOrderedClosingTags):
            return "false"
        closingTagName = reversedOrderedClosingTags[index][1:]
        if x != closingTagName:
            if firstWrongTag == "":
                firstWrongTag = x
            occurrences = occurrences + 1

    if occurrences == 1:
        return firstWrongTag

    if occurrences > 1:
        return "false"

    strParam = "true"
    return strParam


tests = [
    "<div><b><p>hello world</p></b>e</div>",  # true
    "<div><i>hello</i>world</b>",  # div
    "</div><p></p><div>",  # false
    "<b><p>hello world</b></p>",  # false
]

print(CheckDOM(tests[0]))
print(CheckDOM(tests[1]))
print(CheckDOM(tests[2]))
print(CheckDOM(tests[3]))

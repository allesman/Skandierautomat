# SkandierAutomat,
# created by allesman
# {allesman.net|youtube.com/allesman}
# Check out the (german) video I made about this here: 

# Just defining some things
abc = list("abcdefghijklmnopqrstuvwxyz")
vowels = ["a","e","i","o","u"]
cons = list(set(abc) - set(vowels)-set("h"))
nonmuta = list( set(cons) - set("bpckgdt"))
nonliq = list( set(cons) - set("lmnr") )
dipthongs = ["ae", "au", "oe", "eu"]
doublecons = ["z","x"]
units=["--","-vv"]
loglenghts = [["-v","v",""],["","v","v-"],["-","-","-"],["","-","vv"],["vv","-",""],["","-","--v"]]
ends = [ [ ], [ ], [ ], [ ], [ ], ["-","-","v","v","-","v","v","x"],["-","v","v","-","x"]]
hiatvars = [" h","m ","m h"]

# THE MAIN METHOD
# This is the thing containing all the juice
def skandiere(text,versemeter):
    # The given poem is cleaned from all unnecessary characters, made all-lowercase and split into the verses
    verses = text.lower().replace(":","").replace(",","").replace(".","").split(";")
    
    # Now the program cycles through each of these verses and anayses them individually
    for versnumber in range(len(verses)):
        
        # First, again, time to define/reset some stuff
        verse = verses[versnumber]        
        ellisionlocs = []
        ellisionvowels = []
        aphaerese = []
        vowellocs = list()
        lenghts = list()
        vowelcount = 0
        
        # Then the program checks for Ellisions
        i=0
        while i <len(verse)-3:
            if verse[i] in vowels and ((verse[i+1] == " " and verse[i+2] in vowels) or (verse[i+1:i+3] in hiatvars[0:2] and verse[i+3] in vowels)or(verse[i+1:i+4]==hiatvars[2] and verse[i+4 in vowels])):
                # A Hiat was detected, now it has to be decided if it's an Aphaerese or an Ellision
                if verse[i+2:i+4]=="es":
                    # Aphaerese
                    ellisionvowels.append(verse[i+2])
                    verse = verse[:i+1] + verse[i+3:]
                    aphaerese.append(True)
                else:
                    # Ellision
                    ellisionvowels.append(verse[i])
                    verse = verse[:i] + verse[i+2:]
                    aphaerese.append(False)
            i+=1
            aphaerese.append(False)
            ellisionvowels.append(" ")    
        
        # Next, the program figures out, what the meter of the current verse is
        if versnumber % 2 == 0:
            metriccount = int(versemeter[0])
            end = ends[int(versemeter[0])] 
        else:
            metriccount = int(versemeter[2])
            end = ends[int(versemeter[2])]
            givencount = len(end)
        
        # Now it's time to find the vowels, as they are key to detecting the syllables
        for i in range(len(verse)):
            if verse[i] in vowels and verse[i-1]!="q" and not (verse[i]=="i"and (verse[i-1]==" "or i == 0)and verse[i+1] in vowels):
                # Vowel detected
                if verse[i-1] in vowels and verse[i-2]!="q" and not (verse[i-1]=="i"and (verse[i-2]==" "or i-1 == 0)and verse[i] in vowels):
                    # There's another vowel before this one
                    if verse[i-1]+verse[i] in dipthongs:
                        # It's a diphtong, meaning this doesn't count as a new syllable and the previous syllable is long
                        lenghts[len(lenghts)-1] = "-"
                        lenghts.append(" ")
                    else:
                        # The second vowel adds a new syllable
                        vowellocs.append(i)
                        # That means the previous syllable is short
                        lenghts[len(lenghts)-1]=("v")
                        # The lenght of the current one isn't known (yet)
                        lenghts.append("?")
                else:
                    #It's a singular vowel, or the start of two
                    vowellocs.append(i)
                    # The leght is unknown
                    lenghts.append("?")
                
                #If it's the first syllable, it's always long    
                vowelcount += 1
                if vowelcount == 1:
                    lenghts[len(lenghts)-1] = "-"
            else:
                # It's not a vowel
                lenghts.append(" ")
        
        # Insert the lenghts that are predetermined by the meter
        i = len(lenghts)-1
        j = len(end)-1
        while j >= 0:
            if lenghts[i] != " ":
                lenghts[i] = end[j]
                j-=1
            i-=1
        
        #Positionlenghts
        for i in range(len(verse)-len(end)):
            nxtchars = verse[i:i+4].replace(" ","")
            if lenghts[i] == "?":
                if nxtchars[1] in doublecons or (nxtchars[1] in cons and nxtchars[2] in cons and not(nxtchars[1] not in nonmuta and nxtchars[2] not in nonliq)):
                    #The vowel is followed by two consonants, that aren't muta cum liquida
                    lenghts[i] = "-"
        
        #Spaces in the "lenghts"-string are temporarily deleted
        complenghts="".join(lenghts).replace(" ","")
        
        #Setup for later
        finishedparts = "o"*(len(complenghts)-len(end))
        remunits = int((metriccount-4)*2)
        remsylls = len(complenghts)-len(end)
        
        #The next steps are repeate until a solution is found, or it takes too many tries
        tries = 10
        finished = False
        while tries>0 and finished==False:
            tries -= 1
            
            #Logical Lenghts (for an explanation see my video on the program)
            for i in range(len(complenghts)-len(end)):
                if complenghts[i] == "?":
                    for j in loglenghts:
                        if complenghts[i-len(j[0]):i] == j[0] and complenghts[i+1:i+1+len(j[2])] == j[2]:
                            complenghts = complenghts[:i]+j[1]+complenghts[i+1:]
        
            #Determining how many units are already completed
            for i in range(len(complenghts)-len(end)-1):
                for j in units:
                    if complenghts[i:i+len(j)] == j and finishedparts[i:i+len(j)]=="o"*len(j):
                        remunits-=1
                        remsylls-=len(j)
                        finishedparts = finishedparts[:i]+"x"*len(j)+finishedparts[i+len(j):]
                        
            # Checking if all lenghts have been found
            if remsylls==0 and remunits == 0 and finishedparts == "x"*len(finishedparts):
                # If yes, we're done
                finished = True
            else:                
                # If no, try to fill the rest if there is only one possibility (again, for an explanation see my video on the program)
                if (remsylls/remunits).is_integer() and remsylls/remunits > 0:
                    unit = units[int(remsylls/remunits)-2]
                    for i in range(len(finishedparts)):
                        if finishedparts[i] == "o":            
                            complenghts=complenghts[:i]+unit+complenghts[i+len(unit):]
                            finishedparts=finishedparts[:i]+"x"*len(unit)+finishedparts[i+len(unit):]

# Reimplement capitalisation, put actual metric characters on the verse, insert characters demonstrating ellision and update result
        verse = verse[0].upper()+verse[1:]
        for i in range(len(lenghts)):
    	    if i in vowellocs:
                lenghts[i]=complenghts[vowellocs.index(i)]
        i = 0
        while i < len(lenghts):
            if lenghts[i] != " ":
                aphaerese.insert(i,False)
                ellisionvowels.insert(i," ")
            if lenghts[i]=="v":
                verse = verse[:i+1]+"̆"+verse[i+1:]
                i+=1
                lenghts.insert(i," ")
            if lenghts[i]=="-":
                verse = verse[:i+1]+"̄"+verse[i+1:]
                i+=1
                lenghts.insert(i," ")                
            if lenghts[i] =="?":
                verse = verse[:i+1]+"̉"+verse[i+1:]
                i+=1
                lenghts.insert(i," ")
            if lenghts[i] =="x":
                verse = verse[:i+1]+"ͯ"+verse[i+1:]
                i+=1
                lenghts.insert(i," ")    
            i+=1
            
        i=0
        while i<len(ellisionvowels):
            if ellisionvowels[i] != " ":
                if aphaerese[i]:
                    verse = verse[:i] + "͜" +ellisionvowels[i]+"̷"+verse[i:]
                else:
                    verse = verse[:i-1]+ellisionvowels[i] +"̷"+ "͜" +verse[i-1:]
                i+=3
                ellisionlocs.insert(i," ")
                ellisionvowels.insert(i," ")
            i+=1
            
        verses[versnumber] = verse
        
    return verses
    
          
# Now the program just repeats asking for a meter and a poem and uses the method above on it     
print("SkandierAutomat,\ncreated by allesman\n{allesman.net|youtube.com/allesman}\n\nPlease enter the meter of your poem\n{'5-5'=Dactylic Pentameter|'6-6'=Dactylic Hexameter|'6-5'=Elegiac Couplets}:")
meter=input()
while meter not in ["5-5","6-6","6-5"]:
    print(meter+" is not a vald meter.")
    meter = input("Please enter a valid meter:\n")
print("\nNow please enter your poem, use Semicolons ';' as line breaks. :")
while True:
    task = input()   
    analysis = skandiere(task,meter)
    print("\n\nHere's your result:\n")
    print("\n".join(analysis))
    print("\nTo analyse another poem with the meter "+meter+", enter it now, to choose another meter, restart the program:")



###TODO
# -Keep formal characers, like periods
# -Seperating Strokes

# Check out the (german) video I made about this here: https://youtu.be/rfXt_6H9RBU

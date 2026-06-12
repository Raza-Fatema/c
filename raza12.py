import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
print("*************************************************************")
print("WELCOME TO THE DARK SIDE OF INDIA")
print("*************************************************************")
print("DIVERSE INDIA DIVERSE CRIMES IN THE MEMORY OF THOSE WHO LOST THE BATTLES IN SILENCE WE SPEAK FOR YOU")
from IPython.display import Image,display
display(Image(filename="crime scene.jpg"))
print("#################################")
print("Crime is a complex social phenomenon that effects societies worldwide,and India,with its vast population and diverse cultural landscope is no exception. The term crime generally refers to acts that violate legal codes established by the state and are punishable under law.In India crimes range from petty thefts and property-related offenses to more serious crimes like murder,sexual assault,cybercrime,and organized criminal activities.")
print("***************************************************************************")
display(Image(filename="crime.jpg"))
print("SELECT FROM THE GIVEN OPTIONS ABOUT WHICH YOU WANT TO KNOW IN DETAIL:")
print("1.TYPES OF CRIME IN INDIA")
print("2.CRIME TRENDS OVER YEARS")
print("3.CRIME STATISTICS")
print("4.PREVENTION MEASURES")
print("5.CASE STUDY OF SOME FAMOUS CRIMES")
print("********************************************************************")
num=int(input("ENTER YOUR CHOICE:"))
if num==1:
    print("LET'S GET AN INSIGHT OF THE WIDE VARIETY OF CRIMES IN INDIA")
    print("***************************************************************")
    print("Crimes in india encompasses a wide range of unlawful activities,which can be broadly categorized based on their nature,severity,and impact on society")
    crime_types=['MURDER','RAPE','KIDNAPPING','CRIME AGAINST CHILDREN','CYBER CRIME']
    crime_cases=[27721,448211,177335,177335,86420]
    plt.figure(figsize=(10,6))
    plt.bar(crime_types,crime_cases)
    plt.xlabel("NUMBER OF CASES IN THE YEAR 2022",fontsize=12)
    plt.ylabel("CRIME TYPE",fontsize=12)
    plt.title("NUMBER OF DIFFERENT TYPES OF CRIMES IN INDIA IN THE YEAR 2022",fontsize=15)
    plt.tight_layout()
    plt.show()
    print()
    while True:
        print('UDERSTANDING WIDE VARIETIES OF CRIMES IN INDIA:A closer look at the Shadows')
        print("Crime is a mirror to society -reflecting its struggles,challenges and gaps.In India,a diverse nation of over billion people,crime manifests in many forms.")
        print("SELECT THE TYPE OF CRIME ABOUT WHICH YOU WANT TO KNOW IN DETAIL:")
        print("1.1 VIOLENT CRIMES")
        print("1.2 PROPERTY CRIMES")
        print("1.3 WHITE COLLAR CRIMES")
        print("1.4 CYBER CRIMES")
        print("1.5 ORGANIZED CRIMES")
        print("1.6 SEXUAL CRIMES")
        print("1.7 HATE AND COMMUNAL CRIMES")
        print("1.8 EXIT")
        print("************************************************************")
        n=float(input('ENTER THE CRIME TYPE ABOUT WHICH YOU WANT TO KNOW IN DETAIL:'))
        if n==1.1:
            print("*************************************************************")
            print("VIOLENT CRIMES-WHEN WORDS FAIL,VIOLENCE SPEAKS")
            print("When tempers flare and boundaries are crossed violence speaks louder than words.Violent crimes shake communities ,destroy livesand remid us how fragile safety can be.")
            display(Image(filename="violence.jpg"))
            print("MURDER")
            print("Murder is the intentional killng and unlawful killing of another human being with malice aforethought.")
            years=[2013,2014,2015,2016,2017,2018,2019,2020,2021,2022]
            rates=[3.55,3.62,3.35,3.16,3.03,2.99,2.93,2.91,2.94,2.10]
            plt.plot(years,rates)
            plt.xlabel("YEAR")
            plt.ylabel("MURDER RATES")
            plt.title("MURDER RATE IN INDIA FROM 2013 TO 2022")
            plt.show()
            display(Image(filename="hands.jpg"))
            print("MARTIAL MURDER")
            print("Martial murder refers to a killing that takes place within a marriage when one spouse murders the other,form of serious homicide.")
            print("POWER GAMES")
            print("To murder someone committed to gain control,authority,or influence-whether in politics,family,business,or criminal organisations.The goal is to remove an obstacle or seize a position of dominance.")
            print("HONOUR KILLING")
            print("Killing family member usually female family member because they believe that particular member bought shame to the family.")
            print("PSCHOTIC")
            print("Murder committed by someone who has lost touch with reality due to mental illness.It is caused by delusions or hallucinations,not by personal hatred or motive.")
            labels=["MARITAL MURDER","HONOUR KILLING","PSYCHOTIC KILLING","KILLED FOR POWER"]
            sizes=[15,1,4,7]
            colors=['red','blue','green','orange']
            plt.pie(sizes,labels=labels,colors=colors,autopct='%1.1f%%')
            plt.title('MURDER MOTIVES IN INDIA IN 2022')
            plt.axis('equal')
            plt.show()
            print("ASSAULT")
            print("Assault a key category under violent crimes involve the intentional infliction of physical harm or the threat of harm on another person highlighting both the legal and social consequences of violent behaviour.")
            print("TYPES OF ASSAULT")
            print('SIMPLE ASSAULT')
            print("Causing minor injuries or threatening someone without a weapon.")
            print('Example-Pushing,Slapping or verbal threats')
            print('AGGRAVATED ASSAULT')
            print("Involving weapon or actions that cause serious injury or risk of death.")
            print("Example-Stabbing or Shooting")
            print("SEXUAL ASSAULT")
            print("Non consensual sexual contact or behaviour.")
            print("Example-Rape or Molestation")
            print("DOMESTIC ASSAULT")
            print("Assault occuring within a family or household setting.")
            print('Example-Spousal or child abuse')
            print("VERBAL OR PSCHOLOGICAL ASSAULT")
            print("Threats,intimidation or harassement causing emotional harm,even without phyaical contact.")
            assault=['SIMPLE HURT','RIOTS','SEXUAL ASSAULT']
            cases=[2757,1707,11189]
            plt.figure(figsize=(10,6))
            plt.plot(assault,cases)
            plt.title("TRENDS IN ASSAULT CASES IN INDIA IN YEAR 2023")
            plt.xlabel("TYPES OF ASSAULT")
            plt.ylabel("NUMBER OF CASES")
            plt.grid(True)
            plt.tight_layout()
            plt.show()
            print('KIDNAPPING')
            print("Kidnapping a serious violent crime involves the unlawful taling or confinement of a person against their will,often for ransom,coercion,or other criminal motives,posing severe physical and pschological risks to the victim.")
            print('TYPES OF KIDNAPPING')
            print("RANSOM KIDNAPPING")
            print('The victim is abducted for financial gain with demands made for money in exchange of release.')
            print('EXPRESS KIDNAPPING')
            print('A short term abduction often for quick money or valuable ,common in some urban areas.')
            print("PARENTAL OR CUSTODIAL KIDNAPPING")
            print('one parent or guardian takes a child without legal permission,often during custody disputes.')
            print("CRIMINAL GANG OR ORGANISED KIDNAPPING")
            print("Kidnapping carried out by gangs or organised groups sometimes for extortion or trafficking. ")
            print("POLITICAL OR TERRORIST ABDUCTION")
            print("Abduction aimed at maling a political statement,gaining leverage,or spreading fear.")
            print("ABDUCTION FOR EXPLOITATION")
            print("Kidnapping for purpose such as forced labor,sexual exploitation or human trafficking.")
            category=["CHILDREN(45%)","WOMEN(19.8%)","OTHERS(35.2%)"]
            cases=[79884,88605,113000]
            plt.figure(figsize=(8,6))
            plt.bar(category,cases,color=['skyblue','salmon','lightgreen'])
            plt.title("Disribution of kidnapping cases in India in 2023")
            plt.xlabel("category",fontsize=12)
            plt.ylabel("Number of cases",fontsize=12)
            plt.show()
            display(Image(filename='kidnap.jpg'))
        elif n==1.2:
            print("PROPERTY CRIMES")
            print("Property crimes involve offenses where the main goal is to unlawfully aquire or damage someone else's property without necessarily causing physical harm to a person.")
            display(Image(filename="danger.jpg"))
            print("TYPES OF PROPERTY CRIMES")
            print("BURGLARY")
            print("Unlawful entry into a building or property with intent to commit theft or other crime.")
            print("THEFT OR LARCENY")
            print("Taling someone else's property without permission,intending to permanently deprive them of it.")
            print('ROBBERY')
            print("Theft involving force,threat or intimidation against a person.")
            print("ARSON")
            print("Deliberately setting fire to property,causing damage or destruction.")
            print("VANDALISM")
            print('Intentional damage or destruction of property including graffiti or defacement.')
            print('SHOPLIFTING')
            print("Stealing goods from a retail store without paying.")
            crime_types=['BURGLARY','THEFT','ROBBERY','ARSON','VANDALISM']
            crime_percentages=[7.2,42.9,2.1,3.1,6.6]
            plt.figure(figsize=(8,8))
            plt.pie(crime_percentages,labels=crime_types,autopct='%1.1f%%')
            plt.title("DISTRIBUTION OF PROPERTY CRIMES IN INDIA IN THE YEAR 2023",fontsize=14)
            plt.axis("equal")
            plt.show()
        elif n==1.3:
            print("WHITE COLLAR CRIMES")
            print('White collar crimes,often hidden behind desks and boardrooms,involve deceit,fraud,and financial manipulation rather than physical violence-but their impact can drain economies,ruin lives,and shake public trust.')
            print('*******************************************************************')
            display(Image(filename="white.jpg"))
            print("DIFFERENT TYPES OF WHITE COLLAR CRIMES")
            print('********************************************************************')
            print("FRAUD")
            print("Deceptive acts done to secure unlawful gain or cause loss to another person.")
            print("False representation of facts,manipulation of accounts or cheating.")
            print("Example-The SAHARA CHIT FUND scam where lakhs of small investors were cheated of their savings.")
            print('EMBEZZLEMENT')
            print("Thefts or misappropriation of funds placed in someone's trust.")
            print('An employee,banker or trustee secretly diverts company or client funds for personal use.')
            print('Example-Bank employees siphoning off customer money into personal accounts.')
            print("BRIBERY AND CORRUPTION")
            print("Offering,giving,receiving,or soliciting something of value to influence official action.")
            print('Officials or politicians take money/favours in exchange for licenses,contracts,or benefits.')
            print("Example-The Commonwealth Games Scam(2010),involving misallocatio of public funds and bribery.")
            print("TAX EVASION")
            print("Illegal non-payment or underpayment of taxes. ")
            print("Hiding income,falsifying accounts,creating shell companies.")
            print("Example-Celebrities or corporations caught with undeclared assets or black money.")
            print('FORGERY')
            print("Making false documents,signatures,or currency with intent to deceive.")
            print('Fake property paper,couterfeit notes,forged cheques.')
            print("Example-Fake degree rackets or forged land ownership documents.")
            print("INSIDER TRADING")
            print("Trading stocks or securities based on confidential company information.")
            print("Company executives or employees leak unpublished financial resuls to profit in markets.")
            print("Example-The Harshad Mehta Scam(1992),where insider trading and stock manipulation shook India's markets.")
            print("MONEY LAUNDERING")
            print("Making illegaly obtained money appear 'clean' by passing it through legal channels.")
            print("Using shell companies,offshore accounts and layering techniques.")
            print("Example-Drug cartels routing money through real estates deals.")
            print("PROFESSIONAL MISCONDUCT")
            print("Unethical or illegal behaviour by professionals like doctors,lawyers,auditors.")
            print("False medical claims,hiding evidence,manipulating audits.")
            print("Example-Doctors prescribing unnecessary surgeries for profits.")
            print("PONZI AND PYRAMID SCHEMES")
            print("Investment scams where early investors are paid with money from new investors.")
            print("Fraudsters promise'quick and high returns' with no real business model.")
            print("The SARADHA CHIT FUND SCAM(2013) in INDIA which cheated million of investors.")
            crime_types=['FRAUD','BRIBERY AND CORRUPTION','CYBER CRIME','MONEY LAUNDERING','TAX EVASION']
            crime_percentage=[35,25,20,10,10]
            plt.figure(figsize=(10,6))
            plt.bar(crime_types,crime_percentage)
            plt.title("DISTRIBUTION OF WHITE COLLAR CRIMES IN INDIA IN THE YEAR 2023",fontsize=14)
            plt.xlabel("CRIME TYPE",fontsize=12)
            plt.ylabel("PERCENTAGE OF WHITE COLLAR CRIME",fontsize=12)
            plt.tight_layout()
            plt.show()
        elif n==1.4:
            print("CYBER CRIMES")
            print("In today's digital era,crime has moved from dark alleys to bright screens-cyber crimes are the modern battle field where hacker,fraudsters,and criminals exploit technology to steal, deceive,and disrupt lives across the globe.")
            print("*************************************************************")
            display(Image(filename='cyber crime.jpg'))
            print("TYPES OF CYBER CRIMES")
            print("***************************************************************")
            print("HACKING")
            print("***************************************************************")
            print("Unauthorized intrusion into computer system or networks.Hackers exploit system vulnerabilities to steal,delete or manipulate data.")
            print('Example-Banking apps being hacked to transform money illegaly.')
            print("PHISHING")
            print('*****************************************************************')
            print("Fraudulent attempts ,often via emails,messages or fake websites to trick people into revealing sensitive informations like passwords or OTPs.")
            print('Example-Fake SMS claiming to be from banks asking for login details.')
            print("IDENTITY THEFT")
            print("***********************************************************")
            print('Stealing someone personal data like Adhaar number ,PAN card or credit card details to commit fraud or financial crime.')
            print("Example-using stolen Adhaar details to open a fake bank account.")
            print("CYBER STALKING OR ONLINE HARASSEMENT")
            print('************************************************************')
            print("Using internet to harass,bully or threaten someone. This includes sending abusive messages or constant monitoring through social media.")
            print("Example-Sending threatening DMs on Instagram repeatedly.")
            print("FINANCIAL FRAUDS")
            print("*****************************************************************")
            print("Online scams related to credit cards,UPI apps,cryptocurrency and online banking.Victims are tricked into transferring money.")
            print("Example-Fake investment schemes or UPI frauds on apps like Paytm/PhonePe")
            print("RANSOMWARE ATTACKS")
            print("**************************************************************")
            print('Malicious software that encrypts files on a victim system and demand ransome to unlock them.')
            print("Example-WannaCry ransomware attack that hit organisations worldwide.")
            print('CYBER TERRORISM')
            print("******************************************************************")
            print('Using the internet to attack critical infrastructure,spread propaganda or disrupt national security systems.')
            print("Example-Hacking into government websites or defence systems.")
            print("ONLINE CHILD EXPLOITATION")
            print("******************************************************************************")
            print("Distribution of child sexual abuse material,luring minors online or trafficking them through dark web networks.")
            print('Example-illegaly sharing of child pornography on hidden forums.')
            print("INTELLECTUAL PROPERTY THEFT")
            print("*************************************************************************")
            print("Stealing or pirating copyrighted material such as movies,music,books or software.")
            print("Example-illegal movie downloads from piracy websites like Tamil rockers.")
            print("SPREADING FAKE NEWS OR MISINFORMATION")
            print("*********************************************************************")
            print("Deliberately spreading false or misleading contnt through social media to create unrest,confusion or panic.")
            print("Example-Circulating fake news about communal violence on Whatsapp.")
            cyber_crimes={"FRAUD":42699,"SEXUAL EXPLOITATION":3624,"EXTORTION":3624,"OTHERS":15946}
            crime_types=list(cyber_crimes.keys())
            cases=(cyber_crimes.values())
            plt.figure(figsize=(8,6))
            plt.bar(crime_types,cases,color=['red','blue','green','orange'])
            plt.xlabel('TYPES OF CYBER CRIMES',fontsize=12)
            plt.ylabel('NUMBER OF CASE IN 2022',fontsize=12)
            plt.title("CYBER CRIMES IN INDIA IN THE YEAR 2022",fontweight='bold')
            plt.show()
            display(Image(filename="cyber.jpg"))
        elif n==1.5:
            print("ORGANIZED CRIMES")
            print("**********************************************************************")
            print('Organized crime is not random or impulsive-it is crime with a business plan.From drug cartels to human trafficking rings,these powerful networks operate like underground empires,driven by money,power and control.')
            print('****************************************************************')
            print("TYPES OF ORGANISED CRIMES")
            print("DRUG TRAFFICKING")
            print("**********************************************************************")
            print('The illegal production,transportation and sale of narcotics.')
            print("creates addiction,fuels violence and finances other criminal activities.")
            print('Example-cartels smuggling heroin or cocaine across borders.')
            print("HUMAN TRAFFICKING")
            print('***************************************************************')
            print('The illegal trade of peoplr for forced labour,sexual exploitation or organ harvesting. ')
            print('Violates human rights and exploits vulnerable populations.')
            print("Example-women and children trafficked for prostitution or domestic labour.")
            print("ARMS SMUGGLING")
            print('***************************************************************')
            print("Illegal import,export or distribution of firearms and ammunition.")
            print("Fuels violent crimes,terrorism and gang wars.")
            print('Example-smuggling automatic weapons into conflict zones.')
            print("MONEY LAUNDERING")
            print('******************************************************************')
            print("Concealing the origin of illegaly obtained money to make it appar legitimate.")
            print('undermines financial systems and hide the proceeds of crime')
            print("Example-Criminal syndicates routing illicit earnings through shell companies.")
            print('EXTORTION AND PROTECTION RACKETS')
            print("******************************************************************")
            print("Forcing businesses or individuals to pay money for porotection or to avoid them")
            print('Creates fear,disrupts commerce,and empowers criminal organizations.')
            print("Local gangs demanding protection money from shopkeepers.")
            print("SMUGGLING OF GOODS")
            print("***************************************************************")
            print("Illegal import or export of goods like gold,wildlife,counterfeit items,or narcotics.")
            print("Example-Smuggling gold bars or exotic animals across borders.")
            print("ORGANIZED CYBERCRIMES")
            print("************************************************************************")
            print("Coordianted digital attacks for financial gain,hacking or espionage.")
            print("Causes data theft,financial loses and privacy violations.")
            print("Example-large scale ransomware attacks or phishing campaigns run by criminal networks.")
            print('TERRORISM RELATED CRIMES')
            print("***********************************************************************")
            print("Coordinated violent acts by groups to spread fear and achieve politiacal,ideological or religious goals.")
            print("threatens public safety,national security and social stability.")
            print("Example-Bombings or attack orchestrated by extremist organizations.")
            years=[2018,2019,2020,2021,2022]
            drug_trafficking=[12000,13500,14000,14500,15000]
            human_trafficking=[10000,10500,11000,11500,12000]
            arms_smuggling=[8000,8500,9000,9500,10000]
            money_laundering=[15000,16000,16200,16500,16500]
            plt.figure(figsize=(10,6))
            plt.plot(years,drug_trafficking,marker='o',label='DRUG TRAFFICKING')
            plt.plot(years,human_trafficking,marker='o',label='HUMAN TRAFFICKING')
            plt.plot(years,arms_smuggling,marker='o',label='ARMS SMUGGLING')
            plt.plot(years,money_laundering,marker='o',label='MONEY LAUNDERING')
            plt.title("TRENDS OF ORGANIZED CRIMES IN INDIA ",fontsize=14,fontweight='bold')
            plt.xlabel("YEAR")
            plt.ylabel("NUMBER OF CASES")
            plt.grid(True,linestyle='--',alpha=0.5)
            plt.xticks(years)
            plt.legend()
            plt.tight_layout()
            plt.show()
        elif n==1.6:
            print('SEXUAL CRIMES')
            print("***********************************************************************")
            display(Image(filename="rape.jpg"))
            print('Sexual crimes are violent violations that not only harm individuals physically and emotionally but also shake the very foundation of trust and safety in society.They are crimes of power,control and exploitation demanding awareness,prevention and strict justice.')
            print("TYPES OF SEXUAL CRIMES")
            print("************************************************")
            print("RAPE")
            print("******************************************************************")
            print("Non consensual sexual intercourse or penetration af any kind.")
            print("Impact-physical and psychological trauma social stigma for survivors.")
            print("Example-stranger rape,acquiantance rape,marital rape.")
            print('ATTEMPT TO RAPE')
            print('********************************************************************')
            print("Any act with intention to commit rape,even if penetration does not occour.")
            print("Impact-pschological trauma and fear of sexual assault.")
            print("Example-An assailant trying to force a victim without completing thte act.")
            print("SEXUAL HARASSEMENT")
            print("*******************************************************************")
            print("Unwanted sexual behaviour,comments,gestures or advances,especially in workplaces or public places.")
            print("Impact-Emotional distress,work disruption and societal humilation.")
            print("Example-Eve teasing,inappropriate comments at work,stalking.")
            print("MOLESTATION")
            print("*********************************************************************")
            print('Physical contact of a sexual nature without consent often involving children or women.')
            print("Impact-trauma and long-term pschological issues,especially in minors.")
            print("Example-touching or groping in public places or during travel.")
            print("CHILD SEXUAL ABUSE")
            print("*******************************************************************************")
            print("Sexual exploitation of minors ,including physical abuse,pornography,or trafficking.")
            print("Impact-lomg-lasting emotional and mental health consequences.")
            print('Example-child pornography,sexual assault in schools or homes.')
            print('INDECENT EXPOSURE')
            print("*****************************************************************")
            print("Publicly exposing private body parts intending to shock,harass,or offend.")
            print("Impact-psychological distress and societal fear.")
            print("Example-Flashing in public or online platforms.")
            print("VOYEURISM")
            print("******************************************************************")
            print("Secretly observing someone for sexual gratification without their consent.")
            print("Impact-invasion of privacy,trauma and fear.")
            print("Example-Using hidden cameras in changing room or homes.")
            print("SEXUAL EXPLOITATION OR PROSTITUTION RELATED CRIMES")
            print("*********************************************************************")
            print("Forcing or coercing someone into prostitution or exploiting them sexually for money.")
            print("Impact-Physical harm ,trauma and violation of human rights.")
            print("Example-trafficing women or children into sex work.")
            crime_types=["RAPE","ATTEMPT TO RAPE","SEXUAL HARASSEMENT","MOLESTATION","CHILD SEXUAL ABUSE"]
            cases=[31516,7331,2946,1356,36022]
            plt.figure(figsize=(8,8))
            plt.pie(cases,labels=crime_types,autopct='%1.1f%%',colors=['red','blue','green','orange','purple'])
            plt.title("DISTRIBUTION OF SEXUAL CRIMES IN INDIA IN 2022",fontsize=14,fontweight='bold')
            plt.show()
        elif n==1.7:
            print("HATE AND COMMUNAL CRIMES")
            print('********************************************************************')
            print('Hate and communal crimes are the dark side of intolerance,where prejudice,bias and religious or social division turn into violence. These crimes not only harm individuals but threaten the harmony and unity of society itself.')
            print("TYPES OF HATE AND COMMUNAL CRIMES")
            print("*******************************************************************")
            print("COMMUNAL RIOTS")
            print("********************************************************************")
            print("Violent clashes between two or more religious or ethinic communities often triggered by rumours,provocations or historical tensions.")
            print("Impact-loss of life,property damage,displacement,and long term mistrust between communities.")
            print("Example-The 2002 Gujarat riots in India which involved widespread communal violence.")
            print("MOB LYNCHING")
            print("******************************************************************")
            print("Violent attacks by mobs targeting individuals based on religion,caste or community identity often fueled by social media rumours.")
            print("Impact-Physical injury,death,fear among minority communities and breakdown of law and order.")
            print("Example-Cases reported in India where individuals were lynched over alleged cow slaughter or religious bias.")
            print("HATE SPEECH OR INCITEMENT")
            print("**********************************************************************")
            print("Verbal or written communication designed to provoke violence or hostility against a specific group or community.")
            print("Impact-Polarizes communities ,incites violence,spreads misinformation and foster intolerance.")
            print("Example-Social media posts or public speeches inciting communal hatred.")
            print("RELIGIOUS INTOLERANCE CRIMES")
            print("****************************************************************")
            print("Crimes targeting specific religious communities,including attacks on places of worship,religious leaders or followers.")
            print("Impact-Threatens religious freedom creates fear,and damages cultural heritage.")
            print("Example-Desecration of temples,mosques,or churches.")
            print('DISCRIMINATION BASED VIOLENCE.')
            print("*******************************************************************")
            print("Harassement or attacks on individuals due to caste,religion,ethinicity or community identity.")
            print("Impact-social exclusion,trauma,and systemetic inequality")
            print("Examples-Assaults or harassement of minority groups in urban or rural areas.")
            print("VANDALISM OF RELIGIOUS PROPERTY")
            print("***************************************************************")
            print("Deliberate destruction or defacement of religious sites,symbols or property associated with a particular community.")
            print("Impact-causes social fear,cultural loss,and escalation of communal tensions.")
            print('Example-Damaging mosques,temples or churches during riots.')
            print("TARGETED HARASSEMENT OR THREATS")
            print("*****************************************************************")
            print("Direct intimidation,threats or harassement aimed at indviduals or groups because of their community identity.")
            print("Impact-psychological trauma,fear of public places,and supression of minority voices.")
            print("Example-Threatening messages,intimidation of people attending religious events or bullying in school/workplaces.")
            crime_types=["COMMUNAL RIOTS","MOB LYNCHING","HATE SPEECH","RELIGIOUS INTOLERANCE","VANDALISM","DISCRIMINATION"]
            cases_2022=[512,22,1500,800,450,300]
            plt.figure(figsize=(12,6))
            plt.bar(crime_types,cases_2022,color='orange',label='2022')
            plt.title("HATE AND COMMUNAL CRIMES IN INDIA in 2022",fontsize=18)
            plt.xlabel("TYPES OF CRIMES",fontsize=15)
            plt.ylabel("NUMBER OF CASES",fontsize=15)
            plt.legend()
            plt.grid(axis='y',linestyle='--',alpha=0.5)
            plt.tight_layout()
            plt.show()
            display(Image(filename="riot.jpg"))
        elif n==1.8:
            print("\nExiting program.Thank You!")
            break
        else:
            print("\nInvalid Choice!Please enter between 1.1 to 1.8.")
    print('REPRESENTATION OF DIFFERENT TYPES OF CRIMES FROM 2010 TO 2022:')
    data=pd.read_csv("crime.csv")
    print(data)
    print(data.head())
    plt.figure(figsize=(12,6))
    for column in data.columns[1:]:
        plt.plot(data['Year'],data[column],label=column)
        plt.title("CRIME TRENDS IN INDIA(2010-2022)",fontsize=14,fontweight='bold')
        plt.xlabel("YEAR")
        plt.ylabel("NUMBER OF CASES")
        plt.legend()
        plt.grid(True,linestyle='--',alpha=0.6)
        plt.show()
elif num==2:
    print("CRIME TRENDS OVER THE YEARS")
    print("LET'S GET AN INSIGHT OF CRIME TREND OVER THE YEARS.")
    print("*****************************************************************************")
    print('Crimes in India have not remained static;they have shown fluctuating trends across decades depending on social, political and economic conditions. ')
    print("USE OF STUDYING CRIME TRENDS :")
    print('1.Identifying periods of rise or decline in specific crimes.')
    print('2.Understanding the impact of government policies,law enforcement and social reforms.')
    print('3.Analyzing how modernization,urbanization and technology contribute to new types of crimes like cybercrime.')
    print("4.Providing a data driven approach to crime prevention.")
    print("**********************************************************************")
    print("FOR EXAMPLE:")
    print("*Property crimes like theft and burglary were higher in the 1900s but have shown a decline with improved policing and digital security.")
    print('*White collar crimes have increased in the last two decades with globalization and financial fraud.')
    print("*Cyber crimes are rapidly rising year by year,especially post-2015,with increased internal usage.")
    print("*Communal riots and hate crimes show fluctuations,often speaking during politically or socially sensitive periods.")
    print("*Sexual crimes have been increasingly reported after public awareness and stricker laws like the 2012 Nirbhaya case amendments.")
    print("*************************************************************************")
    crime=pd.read_csv("statewise.csv")
    print(crime)
    # Load CSV
    data = pd.read_csv("crime.csv")
    # Extract data for 2021 and 2022
    data_2021 = data[data["Year"] == 2021].iloc[0, 1:]
    data_2022 = data[data["Year"] == 2022].iloc[0, 1:]
    crime_types = data.columns[1:]
    x = np.arange(len(crime_types))
    bar_width = 0.35
    # Plot double bar graph
    plt.figure(figsize=(12,6))
    plt.bar(x - bar_width/2, data_2021, width=bar_width, color='skyblue', label="2021")
    plt.bar(x + bar_width/2, data_2022, width=bar_width, color='orange', label="2022")
    # Labels
    plt.title("Comparison of Crimes in India (2021 vs 2022)", fontsize=20, fontweight='bold')
    plt.xlabel("Types of Crimes", fontsize=18)
    plt.ylabel("Number of Cases", fontsize=18)
    plt.xticks(x, crime_types, rotation=20)
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.show()
    # Load CSV
    data = pd.read_csv("crime.csv")
    # Extract data for 2022
    data_2022 = data[data["Year"] == 2022].iloc[0, 1:]
    crime_types = data.columns[1:]
    # Plot pie chart
    plt.figure(figsize=(8,8))
    plt.pie(data_2022, labels=crime_types, autopct='%1.1f%%', startangle=140, colors=plt.cm.Set3.colors, explode=[0.05]*len(crime_types))
    plt.title("Distribution of Crimes in India (2022)", fontsize=20, fontweight='bold')
    plt.show()
    state=pd.read_csv('actualcrime.csv')
    print(state)
    print("*Crime in India has shown mix trends in 2024 and 2025,with some types of crime declining and other expereincing notable increases,particularly in cybercrime and crime against vulnerable population.")
    print("*Overall Crime Rate Trends in 2024,India's overall crime rate was 445.9 incidents per 100000 people,reflecting a slight decrease of 0.56% compared to 2023.")
    print("*There was a marked rise in registered crimes in 2023 with 6.24 million cases and the crime rate increasing to 448.3 er 100000 people up from 422.2 in 2022.")
    print("*Urban areas continue to report higher crime rate than rural regions with increases particularly in metropolitan cities such as Delhi and Mumbai.")
    print("*Theft remains the most common crime,followed b robbery and assault.")
    print("*Rape cases increased by 1.1% from the pevious year.")
    print("*Kidnapping saw a surge of 5.1% across the country in 2024.")
    print('*Crimes against women rose marginally,with domestic cruelty accounting for 29.8% of such cases in 2023.')
    print('*Crime against children increased by 9.2% primarily under POCSO reflecting both greater vulnerability and improved reporting.')
    print("*Crimes against scheduled tribes(STs) surged by 28.8% largely due to ethnic conflicts in state like Manipur.")
    print("*Emerging crime concerns cyber crime saw an explosive increase in 2023,rising 31.2% with most cases related to financial fraud.")
    print('*Economic crimes such as identity theft and cyber enabled financial crime have escalated in cities with high digital penetration like Bengaluru.')
    print('*While violent crimes like rape and dowry deaths show some decline,online fraud and predatory lending have become increasingly prominent.')
    print("*Uttar Pradesh reported the highest per capita crime rate in 2024 at 7.4,followed by states like Kerala,Maharashtra and Delhi. ")
    print('*Conviction rates vary widely with states like Mizoram and Kerala showing high efficiency,while Assam struggled with backlogs and low conviction.')
    print("*Increased police presence and improved law enforcement have helped reduce some crime rates. ")
    print("*Persistent chalenges include the need for better police training,resource allocation and community partnership to address emerging trends.")
    print('*****************************************************************************')
    # Load simplified CSV
    data = pd.read_csv("comparison.csv")
    while True:
        print("\n--- Crime Data Menu ---")
        print("1. Crime Trends Over Years (Line Chart)")
        print("2. Crime Statistics Comparison (Double Bar Graph)")
        print("3. Chhattisgarh Crime Distribution (Pie Chart)")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")
        if choice == "1":
            # Line chart for Violent Crimes (CG vs India)
            plt.figure(figsize=(10,5))
            plt.plot(data["Year"], data["Violent Crimes (CG)"], marker='o', label="Chhattisgarh")
            plt.plot(data["Year"], data["Violent Crimes (India)"], marker='o', label="India")
            plt.title("Violent Crimes Trend: Chhattisgarh vs India")
            plt.xlabel("Year")
            plt.ylabel("Number of Cases")
            plt.grid(True, linestyle='--', alpha=0.6)
            plt.legend()
            plt.show()
        elif choice == "2":
            # Double bar graph for 2022
            categories = ["Violent Crimes", "Property Crimes", "Crimes Against Women"]
            cg_2022 = list(data.loc[data["Year"]==2022, ["Violent Crimes (CG)", "Property Crimes (CG)", "Crimes Against Women (CG)"]].values[0])
            india_2022 = list(data.loc[data["Year"]==2022, ["Violent Crimes (India)", "Property Crimes (India)", "Crimes Against Women (India)"]].values[0])
            x = range(len(categories))
            bar_width = 0.35
            plt.figure(figsize=(10,6))
            plt.bar([i - bar_width/2 for i in x], cg_2022, width=bar_width, color='crimson', label="Chhattisgarh")
            plt.bar([i + bar_width/2 for i in x], india_2022, width=bar_width, color='teal', label="India")
            plt.xticks(x, categories)
            plt.ylabel("Number of Cases")
            plt.title("Crime Comparison: Chhattisgarh vs India (2022)")
            plt.legend()
            plt.grid(axis='y', linestyle='--', alpha=0.5)
            plt.show()
        elif choice == "3":
            # Pie chart for Chhattisgarh 2022
            categories = ["Violent Crimes","Property Crimes","Crimes Against Women"]
            cg_2022 = list(data.loc[data["Year"]==2022, ["Violent Crimes (CG)","Property Crimes (CG)","Crimes Against Women (CG)"]].values[0])
            plt.figure(figsize=(8,8))
            plt.pie(cg_2022, labels=categories, autopct='%1.1f%%', startangle=140,colors=plt.cm.Set3.colors, explode=[0.05]*len(categories))
            plt.title("Chhattisgarh Crime Distribution (2022)", fontsize=14, fontweight='bold')
            plt.show()
        elif choice == "4":
            print("Exiting the menu. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 4.")
    print('**************************************************************************')
    # Load CSV file
    data = pd.read_csv("statewise.csv")
    print(data)
    # Start menu loop
    while True:
        print("\n--- Crime Statistics Menu ---")
        print("1. View data for a state")
        print("2. Compare two states")
        print("3. Show overall trend (India)")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")
        if choice == "1":
            state = input("Enter state name: ")
            state_data = data[data["State"] == state]
            if not state_data.empty:
                print(state_data)
            else:
                print("State not found in data.")
        elif choice == "2":
            state1 = input("Enter first state: ")
            state2 = input("Enter second state: ")
            comp = data[(data["State"] == state1) | (data["State"] == state2)]
            if not comp.empty:
                print(comp)
            else:
                print("States not found in data.")
        elif choice == "3":
            total = data.groupby("Year")[["Organized_Crimes","Sexual_Crimes"]].sum()
            print("\nOverall India Crime Trend:")
            print(total)
        elif choice == "4":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")
    print("*************************************************************************")
    # Load CSV file
    data = pd.read_csv("murdercases.csv")
    # Start menu loop
    while True:
        print("\n--- Crime Statistics Menu (Murder Cases 2022) ---")
        print("1. View all states data")
        print("2. Show top 5 high-crime states")
        print("3. Show bottom 5 low-crime states")
        print("4. Search crime cases for a specific state")
        print("5. Show highest and lowest crime state")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")
        if choice == "1":
            print("\nComplete Data:")
            print(data)
        elif choice == "2":
            top5 = data.sort_values(by="Number_of_Murder_Cases_2022", ascending=False).head(5)
            print("\nTop 5 High-Crime States:")
            print(top5)
        elif choice == "3":
            bottom5 = data.sort_values(by="Number_of_Murder_Cases_2022").head(5)
            print("\nBottom 5 Low-Crime States:")
            print(bottom5)
        elif choice == "4":
            state = input("Enter state name: ")
            result = data[data["State"].str.lower() == state.lower()]
            if not result.empty:
                print(result)
            else:
                print("State not found in data.")
        elif choice == "5":
            max_state = data.loc[data["Number_of_Murder_Cases_2022"].idxmax()]
            min_state = data.loc[data["Number_of_Murder_Cases_2022"].idxmin()]
            print(f"\nHighest crime state: {max_state['State']} ({max_state['Number_of_Murder_Cases_2022']} cases)")
            print(f"Lowest crime state: {min_state['State']} ({min_state['Number_of_Murder_Cases_2022']} cases)")
        elif choice == "6":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")
    # Hardcoded data for demonstration
    crime_data = { "2018": {"Total Crimes": 150000, "Violent Crimes": 50000, "Property Crimes": 70000, "Cyber Crimes": 3000},"2019": {"Total Crimes": 155000, "Violent Crimes": 52000, "Property Crimes": 71000, "Cyber Crimes": 3500},"2020": {"Total Crimes": 148000, "Violent Crimes": 51000, "Property Crimes": 68000, "Cyber Crimes": 4000},"2021": {"Total Crimes": 160000, "Violent Crimes": 53000, "Property Crimes": 72000, "Cyber Crimes": 4500},"2022": {"Total Crimes": 165000, "Violent Crimes": 54000, "Property Crimes": 73000, "Cyber Crimes": 5000},}
    while True:
        print("\n--- Crime Data Menu ---")
        print("1. View Crime Statistics by Year")
        print("2. Compare Crime Types for a Specific Year")
        print("3. View Yearly Trend Summary")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")
        if choice == "1":
            print("\nCrime Statistics by Year:")
            for year, data in crime_data.items():
                 print(f"{year}: Total Crimes = {data['Total Crimes']}, Violent = {data['Violent Crimes']}, "f"Property = {data['Property Crimes']}, Cyber = {data['Cyber Crimes']}")
        elif choice == "2":
            year_input = input("Enter the year (2018-2022): ")
            if year_input in crime_data:
                data = crime_data[year_input]
                print(f"\nCrime Comparison for {year_input}:")
                print(f"Violent Crimes: {data['Violent Crimes']}")
                print(f"Property Crimes: {data['Property Crimes']}")
                print(f"Cyber Crimes: {data['Cyber Crimes']}")
                print(f"Total Crimes: {data['Total Crimes']}")
            else:
                print("Year not found in data!")
        elif choice == "3":
            print("\nYearly Trend Summary:")
            for year, data in crime_data.items():
                violent_percent = round(data['Violent Crimes'] / data['Total Crimes'] * 100, 1)
                property_percent = round(data['Property Crimes'] / data['Total Crimes'] * 100, 1)
                cyber_percent = round(data['Cyber Crimes'] / data['Total Crimes'] * 100, 1)
                print(f"{year}: Violent {violent_percent}%, Property {property_percent}%, Cyber {cyber_percent}% of total crimes")
        elif choice == "4":
            print("Exiting the menu. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 4.")
    print("***********************************************************************")
    # Read the CSV file
    df = pd.read_csv("rapecases.csv")
    # Menu-driven program using a while loop
    choice = 0
    while choice != 4:
        print("\n--- Sexual Assault Data Analysis (2014–2023) ---")
        print("1. View all data")
        print("2. View data for a specific year")
        print("3. View category-wise total across all years")
        print("4. Exit")
        # Take user input
        try:
            choice = int(input("Enter your choice (1–4): "))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if choice == 1:
            print("\nComplete Dataset:")
            print(df)
        elif choice == 2:
            year = int(input("Enter year (2014–2023): "))
            if year in df['Year'].values:
                row = df[df['Year'] == year]
                print(f"\nData for year {year}:")
                print(row.to_string(index=False))
            else:
                print("Year not found in dataset.")
        elif choice == 3:
            print("\nCategory-wise totals from 2014–2023:")
            totals = df[['Workplace', 'Educational_Institutions', 'Family', 'Public_Places', 'Others']].sum()
            print(totals)
        elif choice == 4:
            print("\nExiting program. Thank you!")
        else:
            print("Invalid choice. Please try again.")
    print("***********************************************************************")
elif num==3:
    print("CRIME STATISTICS")
    # ------------------- LOAD CSV FILES -------------------
    sexual_assault = pd.read_csv('rapecases.csv')
    violent_crimes = pd.read_csv('violent.csv')
    property_economic = pd.read_csv('property.csv')
    statewise_crime = pd.read_csv('stateS.csv')
    cyber_crime = pd.read_csv('cybercrime.csv')
    # ------------------- INTRODUCTION -------------------
    print("""
    =====================================================================
              CRIME STATISTICS ANALYSIS SYSTEM
    =====================================================================
    Welcome to the Crime Statistics Dashboard — a window into India’s
    decade of crime trends. Analyze NCRB-based datasets for various crime
    categories, and uncover patterns with graphs and insights.

    Where data meets justice — uncovering patterns for a safer tomorrow.
    =====================================================================
    """)
    # ------------------- MAIN MENU LOOP -------------------
    main_choice = 0
    while main_choice != 7:
        print("\n================== MAIN MENU ==================")
        print("1. Sexual Assault Statistics")
        print("2. Violent Crimes Overview")
        print("3. Property & Economic Offences")
        print("4. Statewise Crime Comparison")
        print("5. Cyber Crime Trends")
        print("6. Data Insights & Reports")
        print("7. Exit Program")
        try:
            main_choice = int(input("Enter your choice (1–7): "))
        except ValueError:
            print("⚠ Invalid input. Please enter a number.")
            continue
        # ------------------- SEXUAL ASSAULT -------------------
        if main_choice == 1:
            choice = 0
            while choice != 5:
                print("\n--- Sexual Assault Statistics ---")
                print("1. View Full Dataset")
                print("2. View Data for a Specific Year")
                print("3. Category-wise Totals")
                print("4. Plot Trends")
                print("5. Return to Main Menu")
                try:
                    choice = int(input("Enter your choice (1–5): "))
                except ValueError:
                    print("⚠ Invalid input.")
                    continue
                if choice == 1:
                    print(sexual_assault)
                elif choice == 2:
                    year = int(input("Enter Year: "))
                    if year in sexual_assault['Year'].values:
                        data = sexual_assault[sexual_assault['Year'] == year]
                        print(data)
                    else:
                        print("❌ Year not found.")
                elif choice == 3:
                    totals = sexual_assault.drop('Year', axis=1).sum()
                    print("\nCategory-wise Totals (All Years):")
                    print(totals)
                elif choice == 4:
                    sexual_assault.plot(x='Year', y=['Workplace','Educational_Institutions','Family','Public_Places','Others'],
                                    kind='line', marker='o', title='Sexual Assault Trends')
                    plt.xlabel('Year')
                    plt.ylabel('Number of Cases')
                    plt.grid(True)
                    plt.show()
                elif choice == 5:
                    print("Returning to main menu.")
                else:
                    print("❌ Invalid choice.")
                # ------------------- VIOLENT CRIMES -------------------
        elif main_choice == 2:
            violent_crimes.plot(x='Year', y=['Murder','Attempt_to_Murder','Culpable_Homicide','Robbery','Assault'],
                            kind='line', marker='o', title='Violent Crimes Trends')
            plt.xlabel('Year')
            plt.ylabel('Number of Cases')
            plt.grid(True)
            plt.show()
         # ------------------- PROPERTY & ECONOMIC OFFENCES -------------------
        elif main_choice == 3:
            property_economic.plot(x='Year', y=['Theft','Burglary','Fraud','Counterfeiting','Criminal_Breach_of_Trust'],
                               kind='line', marker='o', title='Property & Economic Offences Trends')
            plt.xlabel('Year')
            plt.ylabel('Number of Cases')
            plt.grid(True)
            plt.show()
        # ------------------- STATEWISE CRIME -------------------
        elif main_choice == 4:
            statewise_crime.plot(x='State', y='Total_Crimes', kind='bar', title='Total Crimes by State (Latest Year)')
            plt.xlabel('State')
            plt.ylabel('Number of Crimes')
            plt.xticks(rotation=45)
            plt.grid(axis='y')
            plt.show()
          # ------------------- CYBER CRIME -------------------
        elif main_choice == 5:
            cyber_crime.plot(x='Year', y=['Total_Cyber_Crimes','Financial_Fraud','Sexual_Exploitation','Extortion','Others'],
                         kind='line', marker='o', title='Cyber Crime Trends')
            plt.xlabel('Year')
            plt.ylabel('Number of Cases')
            plt.grid(True)
            plt.show()
        # ------------------- DATA INSIGHTS & REPORTS -------------------
        elif main_choice == 6:
            year = int(input("Enter Year for summary report: "))
            report = {}
            if year in sexual_assault['Year'].values:
                report['Sexual_Assault'] = sexual_assault[sexual_assault['Year']==year].drop('Year',axis=1).sum().sum()
            if year in violent_crimes['Year'].values:
                report['Violent_Crimes'] = violent_crimes[violent_crimes['Year']==year].drop('Year',axis=1).sum().sum()
            if year in property_economic['Year'].values:
                report['Property_Economic'] = property_economic[property_economic['Year']==year].drop('Year',axis=1).sum().sum()
            if year in cyber_crime['Year'].values:
                report['Cyber_Crimes'] = cyber_crime[cyber_crime['Year']==year]['Total_Cyber_Crimes'].values[0]
                total = sum(report.values())
                print(f"\nSummary Report for {year}:")
            for k,v in report.items():
                print(f"{k}: {v}")
        elif main_choice == 7:
            print("Exiting program. Stay aware, stay safe!")
            break
        else:
            print("❌ Invalid main menu choice. Try again.")
    print("**************************************************************************")
    # ---------------- LOAD CSV ----------------
    juvenile_crime = pd.read_csv('juvenile_crime.csv')
    # ---------------- INTRODUCTION ----------------
    print("""
    ===========================================================================
                  JUVENILE CRIME ANALYSIS SYSTEM
    ===========================================================================
    This program allows you to analyze NCRB-based data on crimes committed
    by juveniles in India over the past decade. You can view full datasets,
    year-wise or state-wise summaries, plot trends, and visualize data 
    with bar charts and pie charts.
    Stay informed. Understand patterns. Promote awareness.
    ===========================================================================
    """)
    # ---------------- MAIN MENU ----------------
    menu_choice = 0
    while menu_choice != 6:
        print("\n==================== MAIN MENU ====================")
        print("1. View Full Dataset")
        print("2. Year-wise Analysis")
        print("3. State-wise Analysis")
        print("4. Plot Trends")
        print("5. Data Visualization (Bar & Pie Charts)")
        print("6. Exit Program")
        try:
            menu_choice = int(input("Enter your choice (1–6): "))
        except ValueError:
            print("⚠ Invalid input. Please enter a number.")
            continue
        # ---------------- FULL DATASET ----------------
        if menu_choice == 1:
            print("\n--- Full Juvenile Crime Dataset ---")
            print(juvenile_crime)
        # ---------------- YEAR-WISE ANALYSIS ----------------
        elif menu_choice == 2:
            year = int(input("Enter Year (2014–2023): "))
            if year in juvenile_crime['Year'].values:
                year_data = juvenile_crime[juvenile_crime['Year'] == year]
                print(f"\n--- Juvenile Crime Data for {year} ---")
                print(year_data)
                # Summary of total IPC, SLL, Total Crimes
                ipc_total = year_data['IPC Crimes'].sum()
                sll_total = year_data['SLL Crimes'].sum()
                total_crimes = year_data['Total Crimes'].sum()
                print(f"\nSummary for {year}:")
                print(f"Total IPC Crimes: {ipc_total}")
                print(f"Total SLL Crimes: {sll_total}")
                print(f"Total Juvenile Crimes: {total_crimes}")
            else:
                print("❌ Year not found in dataset.")
          # ---------------- STATE-WISE ANALYSIS ----------------
        elif menu_choice == 3:
            state = input("Enter State Name: ").strip()
            if state in juvenile_crime['State'].values:
                state_data = juvenile_crime[juvenile_crime['State'] == state]
                print(f"\n--- Juvenile Crime Data for {state} ---")
                print(state_data)
                ipc_total = state_data['IPC Crimes'].sum()
                sll_total = state_data['SLL Crimes'].sum()
                total_crimes = state_data['Total Crimes'].sum()
                print(f"\nSummary for {state}:")
                print(f"Total IPC Crimes: {ipc_total}")
                print(f"Total SLL Crimes: {sll_total}")
                print(f"Total Juvenile Crimes: {total_crimes}")
            else:
                print("❌ State not found in dataset.")
                # ---------------- PLOT TRENDS ----------------
        elif menu_choice == 4:
            print("\n--- Plotting Juvenile Crime Trends ---")
            yearly_data = juvenile_crime.groupby('Year')['Total Crimes'].sum()
            plt.figure(figsize=(12,6))
            plt.plot(yearly_data.index, yearly_data.values, marker='o', linestyle='-', color='blue')
            plt.title("Year-wise Total Juvenile Crimes (2014–2023)")
            plt.xlabel("Year")
            plt.ylabel("Number of Crimes")
            plt.grid(True)
            plt.show()
         # ---------------- DATA VISUALIZATION (BAR & PIE) ----------------
        elif menu_choice == 5:
            vis_choice = 0
            while vis_choice != 4:
                print("\n--- Data Visualization Menu ---")
                print("1. Bar Chart: Total Crimes by State (Latest Year)")
                print("2. Pie Chart: IPC vs SLL Crimes (Latest Year)")
                print("3. Bar Chart: Year-wise IPC and SLL Crimes")
                print("4. Return to Main Menu")
                try:
                    vis_choice = int(input("Enter choice (1–4): "))
                except ValueError:
                    print("⚠ Invalid input. Please enter a number.")
                    continue
                latest_year = juvenile_crime['Year'].max()
                latest_data = juvenile_crime[juvenile_crime['Year'] == latest_year]
                if vis_choice == 1:
                    plt.figure(figsize=(14,6))
                    plt.bar(latest_data['State'], latest_data['Total Crimes'], color='teal')
                    plt.title(f"Total Juvenile Crimes by State in {latest_year}")
                    plt.xlabel("State")
                    plt.ylabel("Number of Crimes")
                    plt.xticks(rotation=45, ha='right')
                    plt.grid(axis='y')
                    plt.show()
                elif vis_choice == 2:
                    ipc_total = latest_data['IPC Crimes'].sum()
                    sll_total = latest_data['SLL Crimes'].sum()
                    plt.figure(figsize=(6,6))
                    plt.pie([ipc_total, sll_total], labels=['IPC Crimes','SLL Crimes'],autopct='%1.1f%%', startangle=90, colors=['skyblue','orange'])
                    plt.title(f"IPC vs SLL Crimes in {latest_year}")
                    plt.show()
                elif vis_choice == 3:
                    yearly = juvenile_crime.groupby('Year')[['IPC Crimes','SLL Crimes']].sum()
                    yearly.plot(kind='bar', figsize=(12,6))
                    plt.title("Year-wise IPC vs SLL Crimes (2014–2023)")
                    plt.xlabel("Year")
                    plt.ylabel("Number of Crimes")
                    plt.grid(axis='y')
                    plt.show()
                elif vis_choice == 4:
                    print("Returning to Main Menu...")
                else:
                    print("❌ Invalid choice. Select 1–4.")
              # ---------------- EXIT ----------------
        elif menu_choice == 6:
            print("Exiting Juvenile Crime Analysis System... Stay safe!")
            break
        else:
            print("❌ Invalid menu choice. Please select 1–6.")
    # communal_riot_analysis_pandas.py
    # ------------------------------
    # Read CSV using Pandas
    # ------------------------------
    riots = pd.read_csv("communal.csv")
    # ------------------------------
    # Extract columns into lists
    # ------------------------------
    years = riots['Year'].tolist()
    states = riots['State(s) Involved'].tolist()
    deaths = riots['Deaths'].tolist()
    causes = riots['Cause'].tolist()
    # Clean deaths: remove + and convert to int
    i = 0
    while i < len(deaths):
        try:
            deaths[i] = int(''.join(filter(str.isdigit, str(deaths[i]))))
        except:
            deaths[i] = 0
        i += 1
    # ------------------------------
    # Display menu
    # ------------------------------
    def display_menu():
        print("\n" + "="*60)
        print("COMMUNAL RIOTS ANALYSIS (2010-2022)")
        print("="*60)
        print("1. View all data")
        print("2. Total deaths")
        print("3. Average deaths per year")
        print("4. Year with maximum deaths")
        print("5. Year with minimum deaths")
        print("6. Bar chart of deaths per year")
        print("7. Pie chart of deaths by year")
        print("8. Search by state")
        print("9. Search by cause keyword")
        print("10. Cumulative deaths over years")
        print("11. Year-over-year death change (%)")
        print("12. Years with above-average deaths")
        print("13. Exit")
   # ------------------------------
    # View all data
    # ------------------------------
    def view_all_data():
        i = 0
        print("\nYear\tState(s)\tDeaths\tCause")
        while i < len(years):
            print(f"{years[i]}\t{states[i]}\t{deaths[i]}\t{causes[i]}")
            i += 1
   # ------------------------------
   # Total deaths
   # ------------------------------
    def total_deaths():
        total = 0
        i = 0
        while i < len(deaths):
            total += deaths[i]
            i += 1
        print(f"\nTotal deaths (2010-2022): {total}")
   # ------------------------------
   # Average deaths
   # ------------------------------
    def average_deaths():
        total = 0
        i = 0
        while i < len(deaths):
            total += deaths[i]
            i += 1
        avg = total / len(deaths)
        print(f"\nAverage deaths per year: {avg:.2f}")
   # ------------------------------
   # Year with maximum deaths
   # ------------------------------
    def max_deaths_year():
        max_val = deaths[0]
        year_max = years[0]
        i = 1
        while i < len(deaths):
            if deaths[i] > max_val:
                max_val = deaths[i]
                year_max = years[i]
            i += 1
        print(f"\nYear with maximum deaths: {year_max} ({max_val})")
   # ------------------------------
   # Year with minimum deaths
   # ------------------------------
    def min_deaths_year():
        min_val = deaths[0]
        year_min = years[0]
        i = 1
        while i < len(deaths):
            if deaths[i] < min_val:
                min_val = deaths[i]
                year_min = years[i]
            i += 1
        print(f"\nYear with minimum deaths: {year_min} ({min_val})")
  # ------------------------------
  # Bar chart
  # ------------------------------
    def plot_bar_chart():
        i = 0
        year_labels = []
        death_values = []
        while i < len(years):
            year_labels.append(years[i])
            death_values.append(deaths[i])
            i+=1
        plt.figure(figsize=(12,6))
        plt.bar(year_labels, death_values, color='green')
        plt.title("Communal Riot Deaths per Year (2010-2022)")
        plt.xlabel("Year")
        plt.ylabel("Deaths")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    # ------------------------------
    # Pie chart
    # ------------------------------
    def plot_pie_chart():
        i = 0
        year_labels = []
        death_values = []
        while i < len(years):
            year_labels.append(years[i])
            death_values.append(deaths[i])
            i += 1
        plt.figure(figsize=(10,10))
        plt.pie(death_values, labels=year_labels, autopct="%1.1f%%", startangle=140)
        plt.title("Percentage Distribution of Deaths by Year")
        plt.show()
# ------------------------------
# Search by state
# ------------------------------
    def search_by_state():
        query = input("\nEnter state to search: ").lower()
        i = 0
        found = False
        print("\nYear\tState(s)\tDeaths\tCause")
        while i < len(states):
            if query in states[i].lower():
                print(f"{years[i]}\t{states[i]}\t{deaths[i]}\t{causes[i]}")
                found = True
            i += 1
        if not found:
            print("No records found for this state.")
 # ------------------------------
 # Search by cause
 # ------------------------------
    def search_by_cause():
        query = input("\nEnter keyword to search in causes: ").lower()
        i = 0
        found = False
        print("\nYear\tState(s)\tDeaths\tCause")
        while i < len(causes):
            if query in causes[i].lower():
                print(f"{years[i]}\t{states[i]}\t{deaths[i]}\t{causes[i]}")
                found = True
            i += 1
        if not found:
             print("No records found for this keyword.")
# ------------------------------
# Cumulative deaths
# ------------------------------
    def cumulative_deaths():
        cum_list = []
        cum_sum = 0
        i = 0
        while i < len(deaths):
            cum_sum += deaths[i]
            cum_list.append(cum_sum)
            i += 1
        print("\nYear\tCumulative Deaths")
        i = 0
        while i < len(years):
            print(f"{years[i]}\t{cum_list[i]}")
            i += 1
           # Plot
        i = 0
        plt.figure(figsize=(12,6))
        while i < len(years):
            plt.plot(years[:i+1], cum_list[:i+1], marker='o', color='red')
            i += 1
        plt.title("Cumulative Deaths Over Years")
        plt.xlabel("Year")
        plt.ylabel("Cumulative Deaths")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
# ------------------------------
# Year-over-year change
# ------------------------------
    def yoy_death_change():
        print("\nYear\tYOY Change (%)")
        i = 1
        while i < len(deaths):
            if deaths[i-1] == 0:
                change = 0
            else:
                change = ((deaths[i]-deaths[i-1])/deaths[i-1])*100
            print(f"{years[i]}\t{change:.2f}%")
            i += 1
   # ------------------------------
   # Above-average deaths
   # ------------------------------
    def above_average_years():
        total = 0
        i = 0
        while i < len(deaths):
            total += deaths[i]
            i += 1
        avg = total / len(deaths)
        print(f"\nAverage deaths: {avg:.2f}")
        print("Years with deaths above average:")
        i = 0
        while i < len(deaths):
            if deaths[i] > avg:
                print(f"{years[i]} ({deaths[i]} deaths)")
            i += 1
# ------------------------------
# Main loop
# ------------------------------
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-13): ")
        if choice == '1':
            view_all_data()
        elif choice == '2':
            total_deaths()
        elif choice == '3':
            average_deaths()
        elif choice == '4':
            max_deaths_year()
        elif choice == '5':
            min_deaths_year()
        elif choice == '6':
            plot_bar_chart()
        elif choice == '7':
            plot_pie_chart()
        elif choice == '8':
            search_by_state()
        elif choice == '9':
            search_by_cause()
        elif choice == '10':
            cumulative_deaths()
        elif choice == '11':
            yoy_death_change()
        elif choice == '12':
            above_average_years()
        elif choice == '13':
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please try again.")
  # corruption_analysis
# -------------------------------
# Load CSV
# -------------------------------
    try:
        data = pd.read_csv("corruption.csv")
        print(data.to_string(index=False))
        print("CSV loaded successfully!")
    except FileNotFoundError:
        print("CSV file not found!")
        exit()
        # Convert columns to lists
    years = data['Year'].tolist()
    states = data['State'].tolist()
    total_cases = data['Total_Cases'].tolist()
    arrested = data['Public_Servants_Arrested'].tolist()
    convictions = data['Convictions'].tolist()
    pending = data['Pending_Cases'].tolist()
    causes = data['Major_Cause'].tolist()
# -------------------------------
# Menu Loop
# -------------------------------
    while True:
        print("\n" + "="*50)
        print("CORRUPTION CRIMES ANALYSIS MENU")
        print("="*50)
        print("1. View All Records")
        print("2. Head & Tail of Data")
        print("3. Total Cases Summary")
        print("4. Search by State")
        print("5. Compare Two Years")
        print("6. Bar Chart")
        print("7. Pie Chart")
        print("8. Summary Statistics")
        print("9. Exit")
        print("="*50)
        choice = input("Enter your choice (1-9): ")
        # -------------------------------
    # Option 1: View All Records
    # -------------------------------
        if choice == '1':
            print("\nYear\tState\tTotal\tArrested\tConvictions\tPending\tCause")
            i = 0
            while i < len(years):
                print(f"{years[i]}\t{states[i]}\t{total_cases[i]}\t{arrested[i]}\t{convictions[i]}\t{pending[i]}\t{causes[i]}")
                i += 1
# -------------------------------
    # Option 2: Head & Tail
    # -------------------------------
        elif choice == '2':
            print("\n--- First 3 Rows ---")
            print(data.head(3))
            print("\n--- Last 3 Rows ---")
            print(data.tail(3))
    # -------------------------------
    # Option 3: Total Cases Summary
    # -------------------------------
        elif choice == '3':
            total = 0
            i = 0
            while i < len(total_cases):
                total += total_cases[i]
                i += 1
            print(f"\nTotal corruption cases (2018-2022): {total}")
     # -------------------------------
    # Option 4: Search by State
    # -------------------------------
        elif choice == '4':
            query = input("Enter state to search: ").lower()
            i = 0
            found = False
            while i < len(states):
                if query in states[i].lower():
                    print(f"{years[i]}\t{states[i]}\t{total_cases[i]}\t{arrested[i]}\t{convictions[i]}\t{pending[i]}\t{causes[i]}")
                    found = True
                i += 1
            if not found:
                print("No records found.")
     # -------------------------------
    # Option 5: Compare Two Years
    # -------------------------------
        elif choice == '5':
            try:
                y1 = int(input("Enter first year: "))
                y2 = int(input("Enter second year: "))
                c1 = int(data.loc[data['Year']==y1,'Total_Cases'].sum())
                c2 = int(data.loc[data['Year']==y2,'Total_Cases'].sum())
                if c1 > c2:
                    print(f"{y1} had more cases ({c1}) than {y2} ({c2})")
                elif c2 > c1:
                    print(f"{y2} had more cases ({c2}) than {y1} ({c1})")
                else:
                    print(f"Both years had equal cases: {c1}")
            except:
                print("Invalid year entered!")
    # -------------------------------
    # Option 6: Bar Chart
    # -------------------------------
        elif choice == '6':
            plt.bar(states, total_cases, color='skyblue')
            plt.title("Total Corruption Cases by State")
            plt.xlabel("State")
            plt.ylabel("Total Cases")
            plt.tight_layout()
            plt.show()
    # -------------------------------
    # Option 7: Pie Chart
    # -------------------------------
        elif choice == '7':
            plt.pie(total_cases, labels=states, autopct="%1.1f%%", startangle=140)
            plt.title("Share of Corruption Cases by State")
            plt.show()
    # -------------------------------
    # Option 8: Summary Statistics
    # -------------------------------
        elif choice == '8':
            print("\nSummary Statistics:")
            print(data.describe())
    # -------------------------------
    # Option 9: Exit
    # -------------------------------
        elif choice == '9':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
# ------------------------------
# End of script
# ------------------------------
elif num==4:
    # ==============================================================
#                 CRIME PREVENTION MEASURES 
# ==============================================================
    print("==============================================================")
    print("                 CRIME PREVENTION MEASURES MENU               ")
    print("==============================================================")
    print("This program helps to explore prevention steps for different")
    print("types of crimes. Select an option to learn more.")
    print("--------------------------------------------------------------")
# Start of while loop
    while True:
        print("\n==================== MAIN MENU ====================")
        print("1. Violent Crimes")
        print("2. Property Crimes")
        print("3. White Collar Crimes")
        print("4. Cyber Crimes")
        print("5. Organized Crimes")
        print("6. Sexual Crimes")
        print("7. Hate and Communal Crimes")
        print("8. Juvenile Crimes")
        print("9. Economic Offences")
        print("10. Exit")
        print("===================================================")
        choice = input("\nEnter your choice (1-10): ")
# ======================== 1. VIOLENT CRIMES ========================
        if choice == '1':
            print("\n==================== VIOLENT CRIMES ====================")
            print("These crimes include murder, assault, kidnapping, etc.")
            print("--------------------------------------------------------")
            print("Prevention Measures:")
            print("1. Increase police patrolling in high-crime areas.")
            print("2. Promote self-defense and awareness programs.")
            print("3. Strengthen community watch groups.")
            print("4. Introduce quick response emergency systems.")
            print("5. Encourage anger management sessions.")
            print("--------------------------------------------------------")
            print("Educational Programs:")
            print("- Teach emotional control and non-violent communication.")
            print("- Conduct awareness drives in schools and colleges.")
            print("--------------------------------------------------------")
            print("Law Enforcement:")
            print("- Improve investigation quality and evidence collection.")
            print("- Ensure speedy trials and strict punishments.")
            print("--------------------------------------------------------")
            print("Technological Support:")
            print("- Use drones, cameras, and predictive analytics to detect threats.")
            print("--------------------------------------------------------")
# ======================== 2. PROPERTY CRIMES ========================
        elif choice == '2':
            print("\n==================== PROPERTY CRIMES ====================")
            print("Include theft, burglary, vandalism, and arson.")
            print("---------------------------------------------------------")
            print("Prevention Measures:")
            print("1. Install CCTV cameras and home alarm systems.")
            print("2. Promote night policing and community vigilance.")
            print("3. Educate people to secure homes and valuables.")
            print("4. Record serial numbers of expensive items.")
            print("5. Encourage property registration and insurance.")
            print("---------------------------------------------------------")
            print("Government Role:")
            print("- Increase street lighting and patrolling in urban areas.")
            print("- Introduce awareness programs for rural safety.")
            print("---------------------------------------------------------")
# ======================== 3. WHITE COLLAR CRIMES ========================
        elif choice == '3':
            print("\n==================== WHITE COLLAR CRIMES ====================")
            print("Include fraud, corruption, forgery, insider trading, etc.")
            print("-------------------------------------------------------------")
            print("Prevention Measures:")
            print("1. Strengthen anti-corruption laws.")
            print("2. Conduct internal audits regularly.")
            print("3. Train employees about ethical practices.")
            print("4. Protect whistleblowers who report fraud.")
            print("5. Use AI-based fraud detection systems.")
            print("-------------------------------------------------------------")
            print("Corporate Governance:")
            print("- Encourage transparency and accountability in organizations.")
            print("- Promote good leadership and strict financial control.")
            print("-------------------------------------------------------------")
# ======================== 4. CYBER CRIMES ========================
        elif choice == '4':
            print("\n==================== CYBER CRIMES ====================")
            print("Include hacking, phishing, identity theft, cyberstalking, etc.")
            print("---------------------------------------------------------------")
            print("Prevention Measures:")
            print("1. Use strong passwords and change them regularly.")
            print("2. Avoid sharing personal information online.")
            print("3. Install antivirus and update software frequently.")
            print("4. Be cautious of fake links and spam emails.")
            print("5. Enable two-factor authentication on accounts.")
            print("---------------------------------------------------------------")
            print("Government & Institutional Role:")
            print("- Strengthen cyber laws and awareness drives.")
            print("- Create cyber emergency response teams.")
            print("- Introduce cybersecurity education in schools.")
            print("---------------------------------------------------------------")
# ======================== 5. ORGANIZED CRIMES ========================
        elif choice == '5':
            print("\n==================== ORGANIZED CRIMES ====================")
            print("Include drug trafficking, human trafficking, smuggling, etc.")
            print("-----------------------------------------------------------")
            print("Prevention Measures:")
            print("1. Strengthen border security and intelligence sharing.")
            print("2. Track financial networks of organized groups.")
            print("3. Enforce strict anti-money laundering laws.")
            print("4. Encourage international cooperation against mafias.")
            print("5. Break illegal trade and arms networks.")
            print("-----------------------------------------------------------")
            print("Law Enforcement Role:")
            print("- Provide special training to anti-organized crime units.")
            print("- Protect witnesses and informants from retaliation.")
            print("-----------------------------------------------------------")
# ======================== 6. SEXUAL CRIMES ========================
        elif choice == '6':
            print("\n==================== SEXUAL CRIMES ====================")
            print("Include rape, harassment, stalking, and assault.")
            print("------------------------------------------------------")
            print("Prevention Measures:")
            print("1. Conduct awareness campaigns for gender equality.")
            print("2. Ensure strict and fast justice in assault cases.")
            print("3. Provide safe public transport and lighting.")
            print("4. Install CCTV in sensitive zones and institutions.")
            print("5. Empower women through education and employment.")
            print("------------------------------------------------------")
            print("Support System:")
            print("- Establish counseling centers and helplines.")
            print("- Protect victim identity and ensure rehabilitation.")
            print("------------------------------------------------------")
# ======================== 7. HATE & COMMUNAL CRIMES ========================
        elif choice == '7':
            print("\n==================== HATE & COMMUNAL CRIMES ====================")
            print("Include mob lynching, communal riots, and hate propaganda.")
            print("---------------------------------------------------------------")
            print("Prevention Measures:")
            print("1. Promote peace education and interfaith programs.")
            print("2. Monitor social media for hate content.")
            print("3. Take strict action against rumor spreading.")
            print("4. Encourage community harmony through NGOs.")
            print("5. Strengthen punishment for communal violence.")
            print("---------------------------------------------------------------")
            print("Government Role:")
            print("- Establish peace committees at local levels.")
            print("- Ban extremist organizations and hate groups.")
            print("---------------------------------------------------------------")
# ======================== 8. JUVENILE CRIMES ========================
        elif choice == '8':
            print("\n==================== JUVENILE CRIMES ====================")
            print("Crimes committed by minors due to peer pressure or neglect.")
            print("----------------------------------------------------------")
            print("Prevention Measures:")
            print("1. Focus on child education and moral values.")
            print("2. Provide sports and recreational activities.")
            print("3. Offer counseling and mentorship programs.")
            print("4. Monitor social media use among youth.")
            print("5. Prevent child labor and abuse.")
            print("----------------------------------------------------------")
            print("Rehabilitation:")
            print("- Reform homes should focus on character building.")
            print("- Parents should play an active role in moral guidance.")
            print("----------------------------------------------------------")
 # ======================== 9. ECONOMIC OFFENCES ========================
        elif choice == '9':
            print("\n==================== ECONOMIC OFFENCES ====================")
            print("Include tax evasion, money laundering, and illegal trading.")
            print("------------------------------------------------------------")
            print("Prevention Measures:")
            print("1. Promote transparent financial reporting systems.")
            print("2. Monitor suspicious bank transactions.")
            print("3. Encourage digital payments and traceability.")
            print("4. Conduct awareness campaigns about fake investments.")
            print("5. Strengthen the role of RBI, SEBI, and ED.")
            print("------------------------------------------------------------")
            print("Judicial Measures:")
            print("- Fast-track cases related to financial crimes.")
            print("- Enforce strict penalties for economic frauds.")
            print("------------------------------------------------------------")
# ======================== EXIT ========================
        elif choice == '10':
            print("\nExiting the program...")
            print("==============================================================")
            print("Thank you for using the Crime Prevention Measures Program.")
            print("Always stay aware, responsible, and proactive!")
            print("==============================================================")
            break
# ======================== INVALID INPUT ========================
        else:
            print("\nInvalid choice! Please enter a number between 1 and 10.")
            print("----------------------------------------------------------")
# ======================== CONTINUE SECTION ========================
        cont = input("\nWould you like to view another section? (y/n): ")
        if cont.lower() != 'y':
            print("\n==============================================================")
            print("Thank you for exploring the prevention measures.")
            print("Awareness is the first step to a safer society!")
            print("==============================================================")
            break
# ======================== END OF PROGRAM ========================
    print("\nProgram completed successfully. Goodbye!")
    print("==============================================================")
else:
    # ============================================================
    #             CASE STUDIES OF NOTABLE CRIME CASES IN INDIA
#                     (DETAILED, MENU-DRIVEN)
# ============================================================
     print("==========================================================")
     print("                 CASE STUDIES OF CRIME IN INDIA           ")
     print("==========================================================")
     print("This program provides detailed case studies of important")
     print("criminal incidents in India, including descriptions,")
     print("investigations, legal outcomes, reforms and lessons.")
     print("----------------------------------------------------------")
     input("Press Enter to continue...")
# ============================================================
# MENU-DRIVEN PROGRAM
# - Uses a while loop and simple if/elif/else structure
# ============================================================
     while True:
         print("\n")
         print("=" * 60)
         print("                        MAIN MENU")
         print("=" * 60)
         print("1. Violent Crimes (Detailed Case Studies)")
         print("2. Property Crimes (Detailed Case Studies)")
         print("3. White Collar Crimes (Detailed Case Studies)")
         print("4. Cyber Crimes (Detailed Case Studies)")
         print("5. Organized Crimes (Detailed Case Studies)")
         print("6. Sexual Crimes (Detailed Case Studies)")
         print("7. Hate and Communal Crimes (Detailed Case Studies)")
         print("8. Juvenile and School-related Crimes (Detailed Case Studies)")
         print("9. Economic Offences (Detailed Case Studies)")
         print("10. Exit Program")
         print("=" * 60)
         choice = input("Enter your choice (1-10): ")
# ============================================================
    # 1. VIOLENT CRIMES
    # ============================================================
         if choice == '1':
             print("\n" + "=" * 60)
             print("                  VIOLENT CRIMES - CASE STUDIES")
             print("=" * 60)
             print("\nCASE: NIRBHAYA (DECEMBER 16, 2012) — DELHI")
             print("Location: South Delhi, on a private bus")
             print("Victim: 23-year-old physiotherapy student (referred to as 'Nirbhaya')")
             print("\nDescription:")
             print("- On the night of December 16, 2012, the victim and a male friend boarded a private bus.")
             print("- Six persons on the bus brutally assaulted the male friend and gang-raped the woman.")
             print("- The attackers inflicted grievous injuries including internal damage and brutal physical assault.")
             print("- Victim died on December 29, 2012, due to injuries sustained.")
             print("\nTimeline & Investigation:")
             print("- Rapid police action used CCTV footage and mobile/toll records to trace the bus and suspects.")
             print("- All six accused were arrested within days; one accused was juvenile.")
             print("- Evidence included medical reports, eyewitness testimony, CCTV footage and call records.")
             print("\nLegal Proceedings & Outcome:")
             print("- Fast-track courts processed the case; four adult convicts were awarded death penalty.")
             print("- One convict died in custody; the juvenile was sentenced to institutional rehabilitation.")
             print("- Executions of the four convicts took place after appeals and mercy petitions were exhausted.")
             print("\nLegislative and Social Impact:")
             print("- The Criminal Law (Amendment) Act, 2013 widened definitions, increased penalties, and introduced new offences.")
             print("- New procedures for police, medical care for survivors and fast-track courts were promoted.")
             print("- The case galvanized public protests and policy conversations on women’s safety.")
             print("\nLessons and Remarks:")
             print("- Importance of immediate forensic care and legal aid for survivors.")
             print("- Need for coordinated urban safety measures including street lighting and public transport safety.")
             print("- Civil society and media played major role in keeping the case in public view.")
             print("- The case remains a watershed moment in India’s legal and social response to violent crimes.")
             print("- It also raised debates on sentencing, juvenile justice, rehabilitation and victim compensation.")
             print("\n" + "-" * 60)
             print("CASE: JESSICA LAL (1999) — DELHI")
             print("\nBackground and Description:")
             print("- Jessica Lal, a young model and bartender at a private party, was shot dead when she refused to serve drinks.")
             print("- Powerful individuals were initially implicated but several witnesses recanted under pressure.")
             print("\nInvestigation and Media Role:")
             print("- After initial acquittal, sustained media coverage and public protests prompted reopening of the case.")
             print("- Investigative journalism and public pressure led to new evidence and re-trial.")
             print("\nLegal Outcome:")
             print("- Manu Sharma was convicted of murder in 2006 and sentenced to life imprisonment.")
             print("\nSignificance:")
             print("- The case illustrated the vital role of media and public opinion in justice delivery.")
             print("- Raised awareness about witness intimidation, influence of power, and the need for witness protection mechanisms.")
             print("- Prompted discussions on transparency and police accountability.")
             print("\n" + "-" * 60)
             print("CASE: NITISH KATARA MURDER (2002) — DELHI/UP")
             print("\nIncident Details:")
             print("- Nitish Katara was killed in 2002 due to family opposition to his relationship with Bharti Yadav.")
             print("- Murderers were the brother(s) of Bharti, and it was widely perceived as an 'honour killing'.")
             print("\nInvestigation and Judicial Outcome:")
             print("- Investigations revealed premeditated motive; convictions were obtained after trials.")
             print("\nImpact and Lesson:")
             print("- The case drew attention to personal liberty vs honor-based violence in Indian society.")
             print("- Sparked debates on social reforms and protection for inter-caste/inter-community relationships.")
             print("- Highlighted the need for protective mechanisms for couples under threat.")
             print("=" * 60)
             input("\nPress Enter to return to the main menu...")
# ============================================================
    # 2. PROPERTY CRIMES
    # ============================================================
         elif choice == '2':
             print("\n" + "=" * 60)
             print("                  PROPERTY CRIMES - CASE STUDIES")
             print("=" * 60)
             print("\nCASE: CHENNAI BANK TUNNEL BURGLARY (2012)")
             print("\nOverview:")
             print("- This case involved a well-organised team that dug a tunnel from an adjacent building into a bank vault.")
             print("- The gang targeted safety deposit lockers and stole jewellery, cash and valuables.")
             print("\nDetails of the Heist:")
             print("- The criminals planned for months; they surveyed the building, learned patrol patterns and underground layouts.")
             print("- They used heavy tools to tunnel discreetly, allowing them to access inner vaults without triggering alarms initially.")
             print("\nInvestigation and Arrests:")
             print("- Police used forensic evidence, recovered footprints, and questioned local labour suppliers.")
             print("- Several suspects were arrested; most stolen goods were partly recovered.")
             print("\nImpact:")
             print("- Banks updated locker protocols, introduced motion sensors and vibration alarms.")
             print("- Emphasised the need for better coordination between banks and law enforcement.")
             print("- Insurance norms were re-evaluated to protect locker customers.")
             print("\nLessons:")
             print("- Physical security must work with electronic security; single-layer defenses are vulnerable.")
             print("- Routine checks of adjacent properties and people with access are critical.")
             print("- Importance of accurate asset records for locker contents and serial numbers.")
             print("\n" + "-" * 60)
             print("CASE: KAROL BAGH JEWELLERY HEIST (DELHI, 2019)")
             print("\nSummary:")
             print("- A gang of criminals entered a jewellery shop and executed a carefully planned robbery using inside help.")
             print("- Their knowledge of the shop’s layout allowed them to quickly access display and vault areas.")
             print("\nPolice Action:")
             print("- Investigators checked CCTV footage from multiple cameras, bank transactions, and suspicious movements.")
             print("- Several arrests were made across states; stolen items were partly recovered.")
             print("\nBusiness and Security Reforms:")
             print("- Jewelers increased investment in biometric safes, time-locked vaults, and multiple authentication steps.")
             print("- Shop-keepers started collaborating for shared watch systems in local markets.")
             print("- Suggested regular background checks for employees to avoid insider threats.")
             print("\nSocietal Notes:")
             print("- Crimes targeting valuables often rely on insider information; trust systems must be coupled with verification practices.")
             print("- Retailers were reminded of the value of documented inventory and serialised asset tracking.")
             print("\n" + "-" * 60)
             print("CASE: ATM KIOSK ATTACKS & ROBBERIES (VARIOUS)")
             print("\nPattern of Crime:")
             print("- Attackers target unmanned or remotely located ATMs, disabling alarms and taking cash.")
             print("- Methods have included cutting open machines, using gel/plastic to extract cash, and direct assaults.")
             print("\nSecurity Responses:")
             print("- Banks mandated guards and CCTV at remote locations.")
             print("- Panic buttons, GPS tracking on cash vans, and alarm integration with nearest police stations were implemented.")
             print("- Public banks and private banks coordinated on security standards and emergency response.")
             print("\nConclusion:")
             print("- ATM security requires layered defenses: on-site human presence, remote monitoring and robust alarm systems.")
             print("=" * 60)
             input("\nPress Enter to return to the main menu...")
# ============================================================
    # 3. WHITE COLLAR CRIMES
    # ============================================================
         elif choice == '3':
             print("\n" + "=" * 60)
             print("                 WHITE COLLAR CRIMES - CASE STUDIES")
             print("=" * 60)
             print("\nCASE: HARSHAD MEHTA SECURITIES SCHEME (1992)")
             print("\nBackground:")
             print("- Harshad Mehta abused the banking and securities system to manipulate stock prices.")
             print("- He used fake bank receipts and irregularities in inter-bank transfers to fund huge stock purchases.")
             print("\nHow the Scam Operated:")
             print("- Mehta exploited gaps in the banking system to obtain unsecured funds.")
             print("- He used funds to buy shares, creating artificial demand and inflating prices.")
             print("- When the scheme collapsed, markets experienced massive corrections and investor losses.")
             print("\nInvestigations and Reforms:")
             print("- Journalists and regulators exposed the scam; the RBI and SEBI introduced tighter controls.")
             print("- Banking processes were restructured and monitoring of inter-bank instruments improved.")
             print("\nLegacy:")
             print("- The episode led to reforms in accounting, transparency, and regulatory oversight.")
             print("- It remains an important study in how market manipulation can cause systemic harm.")
             print("\n" + "-" * 60)
             print("CASE: NIRAV MODI & PNB FRAUD (2018)")
             print("\nSummary:")
             print("- Nirav Modi, a jewellery businessman, exploited loopholes to obtain Letters of Undertaking (LoUs) from PNB.")
             print("- These instruments were used to secure large overseas credit without proper collateral or authorisation.")
             print("\nScale and Detection:")
             print("- The fraud was eventually detected by auditors and bank officials; the loss was reported to the RBI and CBI.")
             print("- International cooperation led to arrest warrants and asset freezes abroad.")
             print("\nImpact on Banking Regulations:")
             print("- Prompted strict verification of LoUs and inter-bank communication procedures.")
             print("- Reinforced need for strong internal controls and independent audits.")
             print("\nSocial Consequence:")
             print("- Public trust in large financial institutions was shaken; regulator oversight became more prominent in media debates.")
             print("- The case shows how complex corporate structures can hide malfeasance.")
             print("\n" + "-" * 60)
             print("CASE: VIJAY MALLYA LOAN DEFAULT (KINGFISHER AIRLINES)")
             print("\nOverview:")
             print("- Vijay Mallya’s Kingfisher Airlines defaulted on substantial bank loans; the businessman left India.")
             print("- Legal proceedings and extradition requests followed.")
             print("\nLegal and Policy Result:")
             print("- The Fugitive Economic Offenders Act (2018) was enacted to deal with large-scale economic offenders who flee jurisdictions.")
             print("- Banking sector scrutiny increased for large corporate lending.")
             print("\nLessons:")
             print("- Corporate governance and continuous monitoring of stressed assets are essential.")
             print("- Cross-border legal cooperation is necessary to recover assets and ensure accountability.")
             print("=" * 60)
             input("\nPress Enter to return to the main menu...")
# ============================================================
    # 4. CYBER CRIMES
    # ============================================================
         elif choice == '4':
             print("\n" + "=" * 60)
             print("                  CYBER CRIMES - CASE STUDIES")
             print("=" * 60)
             print("\nCASE: COSMOS BANK CYBER HEIST (2018, PUNE)")
             print("\nIncident Overview:")
             print("- Hackers installed malware into Cosmos Bank’s systems and performed fraudulent transactions.")
             print("- Close to ₹94 crore was siphoned through thousands of ATM withdrawals across many countries.")
             print("\nTechnical Details:")
             print("- Cyber attackers exploited vulnerabilities in bank network and payment routing.")
             print("- They used cloned debit cards and exploited a weakness in the bank’s third-party systems.")
             print("\nInvestigation:")
             print("- Interpol and Indian cybersecurity agencies launched a multi-jurisdiction probe.")
             print("- Investigators traced money flows, frozen some accounts and coordinated with foreign law enforcement.")
             print("\nAftermath and Reforms:")
             print("- Banks improved endpoint security, real-time monitoring and fraud-detection rules.")
             print("- RBI issued stronger cybersecurity guidelines and mandated regular audits.")
             print("\nEducational Takeaway:")
             print("- Institutions must follow defensive-in-depth strategy: regular updates, least privilege, and continuous monitoring.")
             print("- Vendors and third-party integrations must meet strict security standards.")
             print("\n" + "-" * 60)
             print("CASE: ONLINE LOAN APPS & DIGITAL LENDING SCAMS (RECENT YEARS)")
             print("\nPattern:")
             print("- Predatory apps offer instant loans with hidden charges, misuse contact lists, and coerce repayment through harassment.")
             print("- Many unsecured apps collected personal data and misused it for extortion.")
             print("\nRegulatory Response:")
             print("- RBI issued digital lending guidelines, and law enforcement initiated bans on malicious apps.")
             print("- Awareness campaigns targeted smartphone users to avoid sharing personal OTPs or bank details.")
             print("\nImpact on Citizens:")
             print("- Financial distress among vulnerable populations due to extortion and unfair charges.")
             print("- Emphasis on digital literacy, safe app usage and verifying lender credentials.")
             print("\n" + "-" * 60)
             print("CASE: STATE ELECTRIC GRID CYBER ATTACK ATTEMPTS (2020s)")
             print("\nContext:")
             print("- Attacks on critical infrastructure like power grids are a national security concern.")
             print("- Some breaches were attributed to foreign threat actors attempting reconnaissance or disruption.")
             print("\nResponse:")
             print("- Governments and utilities invested in cyber resilience and incident response teams.")
             print("- National-level cyber coordination centers were established to detect and mitigate threats.")
             print("\nLesson:")
             print("- Critical infrastructure must have segregated networks, strict access controls, and regular stress testing.")
             print("=" * 60)
             input("\nPress Enter to return to the main menu...")
# ============================================================
    # 5. ORGANIZED CRIMES
    # ============================================================
         elif choice == '5':
             print("\n" + "=" * 60)
             print("                 ORGANIZED CRIMES - CASE STUDIES")
             print("=" * 60)
             print("\nCASE: DAWOOD IBRAHIM & D-COMPANY (UNDERWORLD)")
             print("\nBackground and Activities:")
             print("- Dawood Ibrahim is accused of leading an extensive organised crime network involved in smuggling, extortion, drug trafficking and terror financing.")
             print("- The group had transnational links and used money laundering to hide proceeds.")
             print("\nMajor Incident: 1993 BOMB BLASTS")
             print("- The 1993 serial bomb blasts in Mumbai killed over 250 people and injured many more.")
             print("- The blasts were linked to organized underworld elements coordinating with local groups.")
             print("\nLaw Enforcement and International Action:")
             print("- Intense investigations, international warrants and sanctions were placed on key accused.")
             print("- Several operatives were arrested and prosecuted in India; others remain at large with cross-border protections.")
             print("\nPolicy & Enforcement Lessons:")
             print("- International cooperation, asset tracking and financial intelligence are vital to combat organized crime.")
             print("- Anti-money laundering controls and sanctions can disrupt criminal networks.")
             print("\n" + "-" * 60)
             print("CASE: VEERAPPAN (SANDALWOOD SMUGGLING; 1980s–2004)")
             print("\nProfile:")
             print("- Veerappan operated for decades in dense forests, smuggling sandalwood and ivory and engaged in violent crimes.")
             print("- He evaded capture due to terrain familiarity and local support networks.")
             print("\nOperation Cocoon and End:")
             print("- The special task force executed Operation Cocoon in 2004, which led to Veerappan’s demise during a police operation.")
             print("\nImpacts:")
             print("- Highlighted need for specialized forest and rural policing operations.")
             print("- Improved coordination among state police forces and intelligence sharing.")
             print("\nLessons:")
             print("- Long-term organized criminal enterprises exploit local grievances and porous governance.")
             print("- Community engagement and alternative livelihoods are needed in affected regions to break criminal influence.")
             print("\n"+"="*60)
             print("CASE: INTERNATIONAL FAKE CURRENCY RACKETS & CROSS-BORDER RACKETEERING")
             print("\nIssue:")
             print("- Counterfeit currency rings often operate with transnational distribution networks.")
             print("- In India, fake currency seizures have revealed circuits that move money via porous borders.")
             print("\nResponse:")
             print("- Focus on detection at border posts, anti-counterfeiting features, and international cooperation.")
             print("- Financial tracking and intelligence units help trace laundering routes.")
             print("=" * 60)
             input("\nPress Enter to return to the main menu...")
# ============================================================
    # 6. SEXUAL CRIMES
    # ============================================================
         elif choice == '6':
             print("\n" + "=" * 60)
             print("                 SEXUAL CRIMES - CASE STUDIES")
             print("=" * 60)
             print("\nCASE: KATHUA RAPE AND MURDER (2018, JAMMU & KASHMIR)")
             print("\nIncident Overview:")
             print("- An 8-year-old girl from a nomadic community was abducted, raped and murdered; the crime site was inside a temple.")
             print("- The case was reported to have communal overtones and generated national outrage.")
             print("\nInvestigative Highlights:")
             print("- Forensic evidence and call data records helped investigators trace involvement.")
             print("- Jurisdictional changes and transfer of trial locations were ordered to ensure impartiality.")
             print("\nLegal Outcome:")
             print("- Several accused were convicted; sentences included life imprisonment.")
             print("\nSocial and Policy Implications:")
             print("- The case reinforced the need for stronger child protection mechanisms and impartial investigation processes.")
             print("- Demonstrated the importance of separating criminal justice from communal politics to ensure fair trials.")
             print("\nLessons:")
             print("- Forensic evidence combined with diligent investigative work is essential.")
             print("- Safety nets for vulnerable communities and child safety education are crucial.")
             print("\n" + "-" * 60)
             print("CASE: UNNAO RAPE CASE (2017 ONWARDS, UTTAR PRADESH)")
             print("\nSummary:")
             print("- The Unnao case involved serious allegations against a political figure and raised questions about police conduct.")
             print("- The alleged victim faced threats, and later, there were related violent incidents including an attack on the victim's family.")
             print("\nInvestigative and Judicial Response:")
             print("- After public attention and legal interventions, special investigation teams probed the case.")
             print("- Convictions were secured after extensive legal processes.")
             print("\nSignificance:")
             print("- Emphasized the vulnerability of victims when accused are politically influential.")
             print("- Led to calls for better witness protection, victim relocation schemes and fast-track judicial procedures.")
             print("\nLessons:")
             print("- Ensure independence of police investigations; reduce political interference.")
             print("- Promote robust support systems for victims including legal aid and counseling.")
             print("\n" + "-" * 60)
             print("CASE: SHAKTI MILLS GANG RAPE (MUMBAI, 2013)")
             print("\nIncident Details:")
             print("- A woman journalist was gang-raped while on assignment in an abandoned building (Shakti Mills).")
             print("- The case highlighted risks to working women and journalists in the field.")
             print("\nJudicial and Legal Reforms:")
             print("- Repeat offender provisions and enhanced punishments were discussed in policy debates.")
             print("- Public conversation around safety measures for women gained momentum.")
             print("\nPractical Measures:")
             print("- Organizations initiated safety protocols and training for women employees working late or in risky places.")
             print("- Media houses began to consider safety measures for journalists in field assignments.")
             print("=" * 60)
             input("\nPress Enter to return to the main menu...")
# ============================================================
    # 7. HATE & COMMUNAL CRIMES
    # ============================================================
         elif choice == '7':
             print("\n" + "=" * 60)
             print("            HATE AND COMMUNAL CRIMES - CASE STUDIES")
             print("=" * 60)
             print("\nCASE: GUJARAT RIOTS (2002)")
             print("\nSequence of Events:")
             print("- After the burning of a train coach in Godhra which killed several passengers, large-scale communal violence erupted in Gujarat.")
             print("- The violence included mass killings, arson, and displacement of communities.")
             print("\nInvestigations and Legal Proceedings:")
             print("- The Supreme Court of India ordered investigations and appointed Special Investigation Teams (SIT).")
             print("- Some convictions were secured in major incidents such as the Naroda Patiya case.")
             print("\nPolicy, Governance and Social Impact:")
             print("- Raised questions about state response, communal tensions and political accountability.")
             print("- Long-term rehabilitation and reconciliation efforts were required for displaced populations.")
             print("\nLessons:")
             print("- Need for rapid, impartial action by law enforcement to prevent escalation.")
             print("- Importance of community-based peace-building initiatives and early warning systems to detect rising tensions.")
             print("\n" + "-" * 60)
             print("CASE: DELHI RIOTS (FEBRUARY 2020)")
             print("\nContext:")
             print("- Violent clashes occurred in North-East Delhi during protests over citizenship legislation.")
             print("- The riots caused extensive loss of life, injury, and property damage.")
             print("\nSecurity and Legal Response:")
             print("- Multiple investigative tracks, including police inquiries and judicial reviews, were launched.")
             print("- Prosecutions and trials have proceeded in several instances, and national conversations on communal harmony resumed.")
             print("\nMeasures and Learnings:")
             print("- Riot control, community relations, and enhanced policing in sensitive areas are key takeaways.")
             print("- Social media monitoring to limit spread of rumours has become an operational practice.")
             print("\n" + "-" * 60)
             print("CASE: MUZAFFARNAGAR RIOTS (2013, UTTAR PRADESH)")
             print("\nBackground:")
             print("- Sparked by local incidents and rapid communal escalation, the violence resulted in many deaths and large-scale displacement.")
             print("\nAftermath:")
             print("- Long-term displacement and rehabilitation of victims were required.")
             print("- The riots influenced policy thinking on community policing and local reconciliation models.")
             print("\nLessons:")
             print("- Local leaders, district administration and civil society must collaborate to prevent flare-ups.")
             print("- Proactive conflict resolution and dialogue reduce chances of violence.")
             print("=" * 60)
             input("\nPress Enter to return to the main menu...")
 # ============================================================
    # 8. JUVENILE & SCHOOL-RELATED CRIMES
    # ============================================================
         elif choice == '8':
             print("\n" + "=" * 60)
             print("           JUVENILE & SCHOOL-RELATED CRIMES - CASE STUDIES")
             print("=" * 60)
             print("\nCASE: RYAN INTERNATIONAL SCHOOL (GURUGRAM, 2017)")
             print("\nIncident Overview:")
             print("- A young student was found dead under suspicious circumstances inside the school.")
             print("- Initial handling raised concerns leading to CBI involvement due to mishandling and misinformation.")
             print("\nInvestigative Developments:")
             print("- Forensic examination and CCTV review suggested involvement of a juvenile student.")
             print("- Case raised awareness about the need for strict security, proper background checks of staff and emergency protocols in schools.")
             print("\nPolicy and Institutional Outcomes:")
             print("- CBSE and other boards issued tighter guidelines for student safety, transport, and staff vetting.")
             print("- Advocacy for counselling programs and mental health support in schools became stronger.")
             print("\nLessons:")
             print("- Schools need clear protocols for emergencies, accurate record keeping and prompt communication with parents.")
             print("- Importance of mental health checks and counselling for students.")
             print("\n" + "-" * 60)
             print("CASE: JUVENILE OFFENDERS IN MAJOR CRIMES (MULTIPLE INSTANCES)")
             print("\nIssues and Debates:")
             print("- Cases where juveniles are involved in violent or sexual crimes raise complex questions about rehabilitation vs punishment.")
             print("- The Juvenile Justice (Care and Protection of Children) Act has been amended to allow trial as adults in rare heinous crimes for ages 16 to 18.")
             print("\nConsiderations:")
             print("- Balancing rehabilitation and community safety is a policy challenge.")
             print("- Focus on family support, counselling, education and trained juvenile justice boards is essential.")
             print("=" * 60)
             input("\nPress Enter to return to the main menu...")
 # ============================================================
    # 9. ECONOMIC OFFENCES
    # ============================================================
         elif choice == '9':
            print("\n" + "=" * 60)
            print("                 ECONOMIC OFFENCES - CASE STUDIES")
            print("=" * 60)
            print("\nCASE: PUNJAB NATIONAL BANK FRAUD (NIRAV MODI, 2018)")
            print("\nNature of Offence:")
            print("- Fraudulent LoUs and manipulation of banking messages were used to obtain credit fraudulently.")
            print("- The scheme involved collusion, falsified documents and weak internal controls.")
            print("\nInvestigations and Actions:")
            print("- CBI, ED and RBI initiated investigations; prosecution and asset attachment followed.")
            print("- International cooperation assisted in tracking assets and arresting suspects abroad.")
            print("\nPolicy Responses:")
            print("- Strengthened bank processes and SWIFT-based verification.")
            print("- Greater scrutiny on master data and cross-border exposures.")
            print("\nTakeaways:")
            print("- Effective internal controls, whistleblower protections and external audits are central to preventing economic crime.")
            print("\n" + "-" * 60)
            print("CASE: KINGFISHER AIRLINES LOAN DEFAULT (VIJAY MALLYA)")
            print("\nFacts:")
            print("- Large non-performing assets and unpaid loans highlighted corporate governance failures.")
            print("- Flight to another country complicated recovery and legal processes.")
            print("\nOutcome:")
            print("- Legal proceedings and asset recovery steps continue; the case influenced new laws on economic fugitives.")
            print("\nPolicy Lessons:")
            print("- Due diligence, continuous monitoring and contingency planning for distressed assets are necessary.")
            print("- Strengthened regulatory frameworks help protect public money and depositors.")
            print("\n" + "-" * 60)
            print("CASE: COAL ALLOCATION AND RELATED SCAMS (VARIOUS YEARS)")
            print("\nContext:")
            print("- Allocation of natural resources and licenses without transparent processes led to allegations and investigations.")
            print("- Several high-value cases prompted judicial scrutiny and policy reform.")
            print("\nImpact:")
            print("- Greater emphasis on transparent auction systems and public accountability.")
            print("- Reforms in public procurement and clearance processes.")
            print("=" * 60)
            input("\nPress Enter to return to the main menu...")
 # ============================================================
    # 10. EXIT
    # ============================================================
         elif choice == '10':
             print("\nExiting the Case Studies Program...")
             print("We hope this compilation provided detailed context, legal outcomes")
             print("and practical lessons from notable crime cases in India.")
             print("Stay aware and supportive of the rule of law.")
             print("=" * 60)
             break
# ============================================================
    # INVALID CHOICE
    # ============================================================
         else:
             print("\nInvalid input. Please enter a number between 1 and 10.")
# Prompt to continue or exit
             cont = input("\nReturn to main menu? (y/n): ")
             if cont.lower() != 'y':
                 print("\nProgram terminated. Thank you for reviewing the case studies.")
                 break
# ============================================================
# END OF PROGRAM
# ============================================================
print("\nProgram completed. Goodbye.")
print("=" * 60)
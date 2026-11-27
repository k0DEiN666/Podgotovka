import re,json,pymupdf
E=pymupdf.open('/home/user/materials/Аттестация_вопросы на сессию_англ1.pdf'); B=pymupdf.open('/home/user/materials/Пособие для инженеров_0 ОБН (2).pdf')
qs=[];unit=1;theme='1.1'
for p in E[:6]:
 t=p.get_text()
 for s in re.split(r'(?m)(?=^Unit |^Theme |^\d+\. )',t):
  if s.startswith('Unit '):unit=int(s[5])
  elif s.startswith('Theme '):theme=re.search(r'\d\.\d',s)[0]
  elif re.match(r'^\d+\. ',s):
   n=int(s.split('.')[0]);q=re.sub(r'\s+',' ',s[s.index('.')+1:]).strip();qs.append(dict(unit=unit,theme=theme if unit!=3 else '3',number=n,front=q))
print('questions',len(qs))
groups=[]
def group(page,lines):
 arr=[x.strip() for x in lines.strip().split('\n') if x.strip()];groups.extend([(x,page) for x in arr]);print('group',len(arr))
group('16–19','''My name is [name]. I was born in [city]. I am a first-year student at [university]. I study [speciality]. In my free time I enjoy [hobbies].
There are [number] people in my family: [members]. My mother works as a [job], and my father is a [job]. We support each other and have a good relationship.
An immediate or nuclear family includes your parents, brothers and sisters, or your spouse and children. An extended family also includes grandparents, aunts, uncles and cousins.
We usually have dinner together, watch films and talk about our day. I enjoy this time because we can share our problems, give advice and support each other.
My favourite family tradition is [tradition]. We usually [describe what you do and when]. I like it because it brings us together and makes everyone feel loved.
My favourite family memory is [an event or trip]. We [describe what happened]. It is special to me because we had a wonderful time together.''')
group('27–28','''A hobby is something that you enjoy doing in your free time. Popular hobbies include collecting stamps or coins, watching films, listening to music, gardening, learning languages and playing computer games.
I enjoy [your hobby]. I usually do it [when and how often]. It helps me relax, improve my skills and spend my free time productively.
Having a hobby is important because it helps us relax, have fun and learn new things. It brings joy and satisfaction into our lives and is essential for our well-being.
A hobby enriches our inner world and helps us develop as people. It allows us to make friends with similar interests, improve our skills and spend time productively.
A hobby gives us a sense of purpose and something to look forward to. It helps us stay focused on our goals and motivates us to learn more and master new skills.''')
group('45–47','''Alexander Stepanovich Popov is famous as the inventor of radio. He developed equipment for transmitting and receiving information using electromagnetic waves.
As a child, Popov enjoyed building constructions with his friends. These practical skills helped him later: he liked installation work and made equipment for his own experiments.
Popov came from a large family with seven children. They barely made ends meet, so he attended a religious school and then a seminary, where he could receive a full secondary education for free.
On May 7, 1895, Popov publicly demonstrated his experiments with transmitting and receiving information using electromagnetic waves. That is why this date is considered the birthday of radio in the textbook.
His contemporaries described him as a brilliant, single-minded and passionate scientist. He worked tirelessly in his laboratory, but was shy, timid, humble and modest, and did not promote himself.
Andrei Nikolaevitch Tikhonov is famous for his contributions to mathematics and mathematical physics. He also founded the Faculty of Computational Mathematics and Cybernetics at Moscow State University and was its dean from 1970 to 1990.
Tikhonov was born into a wealthy family. His father was a merchant, and his caring and energetic mother helped her sons receive the best education. After moving to Moscow, he attended a gymnasium and entered Moscow State University at the age of fifteen.
He published his first paper in 1925 at the age of nineteen, while he was still an undergraduate. This shows that he began doing scientific research very early in his career.
The text highlights his talent, devotion to science, seriousness and determination. He was demanding about scientific work, but also cheerful, positive, wise and humane, with wit, self-irony and a great sense of humour.
His dedication and high scientific standards created a special working atmosphere. His colleagues valued his wisdom, humanity, positive attitude and sense of humour, as well as his outstanding scientific abilities.''')
group('58–64','''British universities offer high-quality, prestigious education, good funding and high graduate employment rates. They are known for academic research and personalized teaching methods.
The two best-known universities are Oxford and Cambridge, collectively called Oxbridge. They are famous for excellence in academic research and teaching, new course modules and personalized teaching.
Students enter university after completing secondary education. According to the text, a bachelor's degree is normally awarded after three years of study.
Further education colleges offer vocational qualifications and apprenticeships. They are often chosen by students who do not pursue a university degree and want practical skills in areas such as IT, business, engineering or healthcare support.
Students apply through UCAS. They complete an application form and provide information about their academic achievements and interests.
A conversion course allows students to switch to a different field of study. Its purpose is to help them retrain or move into a new professional area.
A sandwich course includes a period of on-the-job training between academic terms. It gives students valuable practical experience and can improve their employment prospects after graduation.
After an undergraduate degree, students can look for a job or continue studying for a master's degree and then a PhD. Further study allows them to specialize and do research.
A collegiate university consists of a number of individual colleges. Students belong both to a college and to the university, rather than studying in a single undivided institution.
A college provides a smaller academic and social community, with support and small-group teaching. Colleges are not simply departments for individual subjects; students of different subjects can belong to the same college.
Supervisions at Cambridge and tutorials at Oxford are different names for a similar small-group teaching format. Students discuss their work and ideas with a teacher and receive individualized feedback.
According to the textbook, the two options are a three-year BA in Engineering Science and a four-year BEng in Engineering Science. The BA covers broad topics, while the BEng allows greater specialization.
Postgraduate students can take MSc or DPhil programmes and specialize in areas such as biomedical, electrical or mechanical engineering.
Teaching combines tutorials, lectures, seminars and practical work. Tutorials are small-group sessions in which students discuss and debate topics from lectures and readings with their tutor.
Graduates gain a strong foundation in engineering principles and practical skills. This prepares them for professional engineering work and a range of exciting careers in the field.''')
group('76–80','''Students must pass examinations and fulfil the requirements of their chosen programme at a higher education institution. They need to complete the required courses and other degree requirements.
Higher education is offered by universities, community colleges and other specialized schools.
Compulsory courses are required for all students in a programme. Elective courses are optional and allow students to shape their education according to their interests and goals.
Community colleges are popular because they cost less and suit students who are unsure of their major. Their two-year programmes can lead to a certificate, an associate degree or transfer to a university.
Community colleges mainly offer two-year programmes, certificates and associate degrees at a lower cost. Universities generally offer four-year bachelor's degrees as well as master's and doctoral programmes.
Universities are the most common choice for a bachelor's degree. It typically takes four years to complete.
An advanced degree can lead to more specialized careers and higher-paying jobs. Students develop critical thinking, research and writing skills, although the programmes require considerable time and dedication.
The four undergraduate years are called freshman, sophomore, junior and senior.
A bachelor's degree typically takes four years. A master's degree usually takes one to two years, depending on the programme.
The academic year usually runs from August or September to May or June. It is commonly divided into two semesters.''')
group('95–96','''Russia has national universities, federal universities, national research universities, universities, academies and institutes. Engineering programmes are offered by accredited state and non-state institutions.
Admission is competitive and is based on Unified State Examination results. Applicants need high academic performance, especially in mathematics, physics, computer science and other subjects related to their speciality.
According to the 2012 Law on Education as presented in the textbook, the qualifications are a bachelor's degree, a master's degree and a specialist diploma.
The curriculum includes core subjects such as mathematics and physics, fundamental engineering disciplines and practical training. Students also study humanities, including history, philosophy and foreign languages.
Graduates can work as engineers, project managers or technical consultants in various industries. They can also continue their education with a master's programme.
A full-time bachelor's degree normally takes four years, and a master's degree usually takes two years. Part-time and distance programmes may take longer.
A specialist degree is a traditional Russian qualification offering comprehensive and specialized professional training. According to the text, the programme lasts five years.
Each stage ends with a degree paper or graduation thesis and a final state examination. Students must complete their programme and demonstrate the required knowledge and skills.
Yes. The text describes postgraduate research leading to Candidate of Science and Doctor of Science degrees. These require original research and the public defence of a thesis.
I am studying [speciality] at [university]. I am pursuing a [bachelor's / specialist / master's] degree. This qualification will allow me to work as a [career] or continue my education.''')
group('106–121','''The UK is an island country in Western Europe, northwest of mainland Europe. It consists of England, Scotland, Wales and Northern Ireland.
Great Britain is the island containing England, Scotland and Wales. The United Kingdom includes those three countries and Northern Ireland.
The island of Ireland is divided into the Republic of Ireland, an independent country, and Northern Ireland, which is part of the UK. The Anglo-Irish Treaty of 1921 led to the establishment of the Irish Free State, while Northern Ireland remained in the UK.
The UK has rugged hills and low mountains, with flatter plains in the east and southeast. Its climate is temperate and mild, but often cloudy, rainy and windy. The west is generally wetter than the east.
The UK lies off the northwestern coast of mainland Europe, northwest of France. It has coastlines along the Atlantic Ocean, the North Sea and the English Channel.
The UK has a temperate, mild maritime climate. Its surrounding seas and the Gulf Stream moderate temperatures, although much of the year is cloudy and rainy.
The text mentions Roman incursions beginning in 55 BC, Viking conquests led by Halfdan Ragnarsson and Ivar the Boneless, and the Norman Conquest of 1066 under William the Conqueror.
In 1066, the Norman Conquest took place. William the Conqueror took the English crown, an event that influenced the country's cultural and political development.
The Danelaw was the part of England occupied by the Vikings where Danish laws prevailed over Anglo-Saxon laws.
In 1603, England and Scotland came under the same monarch when James VI of Scotland became James I of England. In 1707, the two countries were formally united as Great Britain.
The UK has a highly developed economy and is a major financial centre. Services and industry account for most economic activity, while agriculture employs a small proportion of the workforce.
Services and industry contribute most. Industrial products include machinery, power and automation equipment, aircraft, motor vehicles, ships, electronics, communications equipment, metals, chemicals, textiles and processed food.
The system can seem confusing because there are many political parties and branches of government. The country is both a monarchy and a democracy, with different roles for the monarch, Parliament and government.
The monarch is the head of state, but not the head of government. The role is mainly ceremonial, while most decisions about running the government are made by the Prime Minister and the government.
The UK is a parliamentary democracy under a constitutional monarchy.
In a parliamentary democracy, elected representatives make laws and hold the government to account. Under a constitutional monarchy, the monarch is head of state, while the Prime Minister heads the government and exercises political leadership.
Parliament exercises legislative power by making or removing laws. The government exercises executive power by implementing and enforcing laws. Independent courts exercise judicial power, and the Supreme Court is the highest court.
Parliament consists of the House of Commons and the House of Lords. Both make laws, scrutinize the government and debate public issues. The Commons is elected and approves taxation and funding; the unelected Lords revises legislation and investigates public policy.
An uncodified constitution is not collected in a single legal document; it includes different written rules and unwritten conventions. Supporters argue that putting all legal, political, ethical and social rules into one definitive list risks oversimplification.''')
group('130–145','''The USA is mainly in North America, between Canada and Mexico, with coasts on the Atlantic and Pacific Oceans. Its landscapes include eastern hills and low mountains, central plains and high western mountains, as well as deserts and tropical islands.
The USA is located mainly in North America. The contiguous states border Canada to the north and Mexico to the south, with the Atlantic Ocean to the east and the Pacific Ocean to the west. Alaska is in the northwest of North America, and Hawaii is in the Pacific.
The USA has a wide range of climates. These include temperate conditions in many regions, arctic conditions in Alaska, tropical conditions in Hawaii and southern Florida, and dry or desert climates in the southwest.
The population is highly diverse. It includes Indigenous peoples and people descended from immigrants from Europe, Africa, Asia and Latin America, creating a wide variety of cultures and traditions.
The economy includes highly developed industry, services and agriculture. Major industries include petroleum, steel, motor vehicles, aerospace, telecommunications, electronics and food processing. The USA strongly influences global trade and international investment because of the size of its economy.
The federal government deals with national matters and powers assigned by the Constitution. State governments handle matters such as schools, state courts, local government and trade within a state. Some powers, including taxation and infrastructure, are shared.
The President heads the executive branch, serves as head of state and commander-in-chief, and enforces laws. Cabinet members advise the President. The Vice President takes over if the President can no longer perform the duties of office. The President can veto legislation.
The two major parties are the Democratic Party and the Republican Party. They dominate national politics and compete for seats in Congress. Their traditional symbols are the donkey and the elephant respectively.
The legislative branch is Congress. Its two main functions are to make federal laws and allocate the money needed to run the government. It also checks the executive branch.
Congress has two chambers: the House of Representatives and the Senate. Representation in the House is based on state population. The Senate has one hundred senators, two from each state, serving six-year terms.
State governments administer state courts, establish schools, oversee local governments and regulate trade within their state. They also share powers with the federal government, such as collecting taxes, building infrastructure and overseeing elections.
Checks and balances prevent any one branch from becoming too powerful. The President may veto laws, Congress may override a veto with a two-thirds vote in each chamber, the Senate confirms appointments, and courts assess whether laws are constitutional.''')
group('158–163','''Russia spans Europe and Asia and eleven time zones. It has coasts on the Atlantic, Pacific and Arctic Oceans. The Urals form a boundary between Europe and Asia. The Volga flows into the Caspian Sea, and Lake Baikal in southern Siberia is the world's deepest lake and largest freshwater lake by volume.
Russia has very diverse landscapes and climates. The northern tundra is extremely cold and has permafrost. Farther south are the coniferous forests of the taiga, then temperate broadleaf forests and treeless steppe grasslands.
The text highlights agriculture, forestry and wood processing, fishing, mining, energy production and machine building. Agriculture produces grain; forests supply timber, pulp and paper; fishing supplies seafood; mineral and energy resources support industry and exports.
The harsh climate limits farming, and agricultural land makes up no more than one-sixth of the territory according to the text. Grain is the main agricultural product, especially wheat, followed by barley, rye and oats.
Grain is the main product mentioned in the text. Wheat is the chief grain, followed by barley, rye and oats.
Key industries include forestry, pulp and paper, woodworking, fishing, mining, oil and gas, and machine building. Factories produce generators, turbines, vehicles, locomotives, machine tools and defence equipment.
Russia has extensive reserves of coal, oil and natural gas, as well as iron ore and non-ferrous, rare and precious metals. The text mentions copper, gold, nickel, platinum, lead, zinc, aluminium, cobalt and other minerals.
The textbook describes the Russian Federation as a federal, semi-presidential republic, with several branches and levels of government.
According to the textbook, executive power is shared by the President and the Government headed by the Prime Minister. The Government implements domestic and foreign policy, prepares the federal budget, oversees financial and monetary policy and protects rights and the rule of law.
The President is head of state and commander-in-chief. The President determines the basic domestic and foreign policy, deals with citizenship, awards state decorations, grants pardons and appoints the Prime Minister subject to State Duma approval.
The Federation Council is the upper house of the Federal Assembly and represents the federal entities. Its special powers include calling presidential elections, removing the President through impeachment procedures and deciding on the use of armed forces outside Russia.
The State Duma is the lower house of the Federal Assembly. It has 450 deputies elected for five-year terms. It considers bills first and sends adopted legislation to the Federation Council for further consideration.
The executive branch consists of the President and the Government headed by the Prime Minister. The legislative branch is the Federal Assembly, comprising the State Duma and the Federation Council. Judicial power is exercised by the courts.''')
assert len(groups)==len(qs),(len(groups),len(qs))
for i,(q,(a,p)) in enumerate(zip(qs,groups)):
 q.update(id='q'+str(i),kind='questions',back=a,pages=p,source='Пособие • с. '+p)
 if i in [0,1,3,4,5,7,55]:q['note']='Шаблон личного ответа: замените данные в квадратных скобках на свои. Пример построен на лексике пособия.'
 if i in [29,30,31,44,45]:q['note']='Пример ответа к видео-заданию. В PDF нет транскрипта или готового ответа; формулировку необходимо сверить с видео.'
 if i==32:q['note']='Воспроизведено по пособию 2023 года, а не по актуальным программам Oxford.'
 if i>=94:q.setdefault('note','Ответ сокращён по пособию 2023 года. Это учебная формулировка, не справка об актуальном законодательстве.')
 # retain actual relevant passage for inspection, narrow source range to avoid excessive text
 if i<6:ps=[16,17,19]
 elif i<11:ps=[27,28]
 elif i<21:ps=[45,46,47]
 elif i<29:ps=[58]
 elif i<32:ps=[61,62,63]
 elif i<36:ps=[64]
 elif i<43:ps=[76]
 elif i<46:ps=[78,79,80]
 elif i<56:ps=[95,96]
 elif i<75:ps=[106,107,108] if i<68 else [119,120,121]
 elif i<80:ps=[130,131,132]
 elif i<87:ps=[143,144,145]
 elif i<94:ps=[158,159]
 else:ps=[162,163]
 q['excerpt']='\n\n'.join('Страница '+str(n)+'\n'+B[n-1].get_text() for n in ps)
 q['pages']='–'.join(map(str,[ps[0],ps[-1]])) if len(ps)>1 else str(ps[0]);q['source']='Пособие • с. '+q['pages']
vocab=[]
for pi in range(6,17):
 t=E[pi].get_text();m=re.search(r'Unit (\d)',t)
 if m:unit=int(m[1])
 # numbered entries, including linebreak after number
 for m in re.finditer(r'(?:^|\n)(\d+)\.\s+(.+?)(?=\n\d+\.\s|\nNote!|\nAdjectives|\nNouns|\Z)',t,re.S):
  s=re.sub(r'\s+',' ',m[2]).strip()
  # split at en dash; no numbered explanatory lines
  if '–' not in s:continue
  en,ru=s.split('–',1)
  if not re.search('[А-Яа-я]',ru):continue
  vocab.append(dict(id='v'+str(len(vocab)),kind='words',unit=unit,theme=str(unit),front=en.strip(),back=ru.strip(),source='Перечень • с. '+str(pi+1),pages=str(pi+1)))
# Additional vocabulary supplied as diagrams and tables, not numbered lists
extra={2:[('to pass an exam','успешно сдать экзамен'),('to fail an exam','провалить, не сдать экзамен'),('to retake an exam','пересдавать экзамен'),("Bachelor’s degree",'степень бакалавра'),("Master’s degree",'степень магистра'),('Doctorate (PhD)','степень доктора философии; в примечании перечня сопоставляется со степенью кандидата наук'),('Associate degree','степень младшего специалиста (ассоциата)'),('Specialist degree','степень специалиста'),('undergraduate degree/course','бакалавриат'),('graduate degree/course','магистратура'),('postgraduate degree/course','аспирантура')],3:[('to make laws','издавать законы'),('to break laws','нарушать законы'),('to reject laws','отклонять законы'),('branches of power','ветви власти'),('executive branch','исполнительная ветвь власти'),('legislative branch','законодательная ветвь власти'),('judicial branch','судебная ветвь власти')]}
for u,ls in extra.items():
 for en,ru in ls:vocab.append(dict(id='v'+str(len(vocab)),kind='words',unit=u,theme=str(u),front=en,back=ru,source='Перечень • с. '+('12–13' if u==2 else '14–16')))
print('vocab',len(vocab));json.dump(qs+vocab,open('/home/user/source/data.json','w'),ensure_ascii=False)

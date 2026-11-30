paragraph="Morning routines set the tone for the rest of the day, turning a rushed start into a calm, productive experience. Taking just fifteen minutes to stretch, drink a glass of water, and review your top priorities helps clear mental clutter before emails and notifications take over. Rather than reacting to whatever demands your attention first, you begin the morning with intention and focus." \
" Over time, these small, consistent habits build momentum that carries through even the busiest afternoonThis is  my  house it has five rooms my house is very neat and clean it has two bathrooms also a drawing room and a beautiful lawn my mom cooks tasty food i also cook food for my family.   "
segment=(paragraph.lower()).split()
unique_words=set()
for i in segment:
    if i.isalnum()==True:
        unique_words.add(i)
print(unique_words)

#
# 在……上补充一行或多行代码
# 可修改其他代码
#

stop_word=['我们','同时','之后','更好','这些','进行']

#第一问：读文件，统计文件中的字符数
f1=open('data301.txt','rt')
txt=f1.read()
print(f'素材文件的字符个数{len(txt)}')


#第二问：统计词频，输出长度大于1的词的个数，排除特殊词

import jieba
word_count={}


txt_wordslist=jieba.cut(txt)
for word in txt_wordslist:
    if len(word)>1  and word not in['我们','同时','之后','更好','这些','进行'] :
         word_count[word]=word_count.get(word,0)+1
        
print("长度大于1且不相同的词的个数是{}。".format(len(word_count.items())))
wordlist=list(word_count.items())
wordlist.sort(key=lambda x:x[1],reverse=True)
topword=wordlist[0][0]
print("词频最大的词是：{}".format(topword))

#第三问：将长度大于1并且词频最大的词所在的句子，排除特殊词

sentence_list=txt.split('。')
f2=open('out301.txt','w')

for sentence in sentence_list:
    if topword in sentence:
        f2.writelines(sentence+'\n')
f2.close()
       





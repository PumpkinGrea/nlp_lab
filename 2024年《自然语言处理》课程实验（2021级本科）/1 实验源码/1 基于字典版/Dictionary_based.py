class Tokenizer(object):
    def __init__(self, words, max_len):
        self.words = words
        self.max_len = max_len

    def fmm_split(self, text):
        '''
        正向最大匹配分词算法
        :param text: 待分词字符串
        :return: 分词结果，以list形式存放，每个元素为分出的词
        '''
        text_=text
        result=[]
        index=self.max_len
        while len(text_)>0:
            if index==0:
                print("正向匹配该词不存在")
                return []
            if text_[:1]=='，'or text_[:1]=='。':
                result.append(text_[:1])
                text_=text_[1:]
                index=self.max_len
            if text_[:index] in self.words:
                result.append(text_[:index])
                text_=text_[index:]
                index=self.max_len
            else:
                index-=1
        return result
        pass

    def rmm_split(self, text):
        '''
        逆向最大匹配分词算法
        :param text: 待分词字符串
        :return: 分词结果，以list形式存放，每个元素为分出的词
        '''
        text_=text
        result=[]
        index=self.max_len
        while len(text_)>0:
            if index==0:
                print("逆向匹配该词不存在")
                return []
            if text_[-1:]=='，'or text_[-1:]=='。':
                result.insert(0,text_[-1:])
                text_=text_[:-1]
                index=self.max_len
            if text_[-index:] in self.words:
                result.insert(0,text_[-index:])
                text_=text_[:-index]
                index=self.max_len
            else:
                index-=1
        return result
        pass

    def bimm_split(self, text):
        '''
        双向最大匹配分词算法
        :param text: 待分词字符串
        :return: 分词结果，以list形式存放，每个元素为分出的词
        '''
        result_fmm=self.fmm_split(text)
        result_rmm=self.rmm_split(text)
        len_fmm=len(result_fmm)
        len_rmm=len(result_rmm)
        if len_fmm>len_rmm:
            return result_rmm
        elif len_fmm<len_rmm:
            return result_fmm
        else:
            single_fmm=0
            single_rmm=0
            for i in range(len(result_fmm)):
                if len(result_fmm[i])==1:
                    single_fmm+=1
                if len(result_rmm[i])==1:
                    single_rmm+=1
        if single_fmm<single_rmm:
            return result_fmm
        else:
            return result_rmm    
        pass


def load_dict(path):
    tmp = set()
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            word = line.strip().split(' ')[0]
            tmp.add(word)
    return tmp


if __name__ == '__main__':
    words = load_dict('dict.txt')
    max_len = max(map(len, [word for word in words]))

    # test
    tokenizer = Tokenizer(words, max_len)
    texts = [
        '研究生命的起源',
        '无线电法国别研究',
        '人要是行，干一行行一行，一行行行行行，行行行干哪行都行。'
    ]
    for text in texts:
        # 前向最大匹配
        print('前向最大匹配:', '/'.join(tokenizer.fmm_split(text)))
        # 后向最大匹配
        print('后向最大匹配:', '/'.join(tokenizer.rmm_split(text)))
        # 双向最大匹配
        print('双向最大匹配:', '/'.join(tokenizer.bimm_split(text)))
        print('')

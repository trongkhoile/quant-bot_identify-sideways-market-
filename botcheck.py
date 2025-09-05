import backtrader as bt
import datetime
class SmaCross(bt.Strategy):
    def __init__(self):
        # Tạo 2 đường MA
        self.sma_fast = bt.indicators.ExponentialMovingAverage(self.data.close, period=34)
        self.sma_slow = bt.indicators.ExponentialMovingAverage(self.data.close, period=89)
        self.sma_200 = bt.indicators.ExponentialMovingAverage(self.data.close, period=200)
        self.ch = 0
        self.cl = 100000000000000000
        self.count = 0
        self.check = 0
        self.checksw = 0
    def next(self):
        dt_utc = self.data.datetime.datetime(0)
        hour = dt_utc.hour
        minute = dt_utc.minute
        day = dt_utc.day
        month = dt_utc.month
        o = self.data.open[0]
        c = self.data.close[0]
        l = self.data.low[0]
        h = self.data.high[0]
        sma34 = self.sma_fast[0]
        sma89 = self.sma_slow[0]
        sma200 = self.sma_200[0]

        if not self.position:  
            if  c > o and self.count >=10 and self.check == 1 and c > self.ch:
                self.buy(size=0.01)  
            elif c < o and self.count >=10 and self.check == 1 and c < self.cl:
                self.buy(size=0.01)
        else:
                self.close()
                self.count = 0
                self.ch = 0
                self.cl = 100000000000000000
                self.check = 0
        if c > o:
            if h > self.ch:
                self.check = 0
                self.ch = h
                self.count = 0
            if l < self.cl:
                self.check = 0
                self.cl =l
                self.count= 0
            if h < self.ch and l > self.cl:
                self.count += 1
            if self.count >= 2 and self.check == 0 and c >= ((h-l)/2 + l):
                self.check =1 
        elif o > c:
            if l < self.cl:
                self.check = 0
                self.cl = l
                self.count = 0
            if h > self.ch:
                self.check = 0
                self.ch =h
                self.count= 0
            if h < self.ch and l > self.cl:
                self.count += 1
            if self.count >= 2 and self.check == 0 and c <= (h-(h-l)/2 ):
                self.check =1 
        print(self.ch, self.cl)   
        print(day,month,hour,minute,self.count,self.check) 
cerebro = bt.Cerebro()
cerebro.addstrategy(SmaCross)

data = bt.feeds.GenericCSVData(
    dataname='BTCUSDT_futures_data.csv',
    dtformat='%Y-%m-%d %H:%M:%S',
    timeframe=bt.TimeFrame.Minutes,
    compression=15,  
    openinterest=-1
)
cerebro.adddata(data)


cerebro.broker.set_cash(10000) 
cerebro.broker.setcommission(commission=0.05)  

print("I:", cerebro.broker.getvalue())
cerebro.run()
print("E:", cerebro.broker.getvalue())
cerebro.plot(style='candle')

![[数据里面有什么？.png|601]]这里的rate我猜测是采样率信息100Hz（会不会太低了？还没有找到sampling rate在哪里，暂且按照100Hz来计算）。这里有三个导管：CS catheter, 20电极的Magnetic catheter，还有用于消融的navistar catheter，每个导管都有在annotation的时刻各电极的位置信息，以及在一段时间内的各电极的位置信息。(numbers from 1 to 237，237在不同的病人中不一定都一样，可以遍历找到最大的number再停止）以下是各个导管有什么用途：
![[各导管用途.png]]最后是最重要的1-Map_P*numbers*_ECG_Export.txt (numbers from 1 to 237，237在不同的病人中不一定都一样，可以遍历找到最大的number再停止）

这里的1-237应该是不同的时间段的数据片段，每一个数据片段里面都有这一小段时间的electrogram data。每一个ECG export的数据内容是：173列随时间变化的数据。我们主要关注的就是magnetic标测导管，而标测导管的数据中，其中unipolar mapping channel的20列是从31列 20A_1(31) 到50列 20A_20(50)，其中bipolar mapping channel的19列是从113列 20A_1-2(113) 到20A_19-20(131)。
一个典型的electrogram 标测数据信息txt文本如下：（中间有一些小点空格tab转行等等要注意如何读取）
![[electrogram标测数据信息.png]]

对应的20个电极的空间位置信息则是在： 1-Map_P*numbers*_MAGNETIC_20_POLE_A_CONNECTOR_Eleclectrode_Positions.txt  (numbers from 1 to 237，237在不同的病人中不一定都一样，可以遍历找到最大的number再停止）

其中的时间长度都是对应的， column name: Time
一个典型的标测导管数据信息txt文本如下：（中间有一些小点空格tab转行等等要注意如何读取）
![[标测导管位置信息.png]]



数据中还有一些RF射频contact force contact force压力传感器的压力信息，这个暂且不分析。

文件夹的遍历规律，以其中一个举例：
C:\Users\hw1616\Downloads\Dr_zhou\data\carto_data\Patient 2022_03_03\Study 1\Export_Study-1-09_22_2022-12-08-01

这个C:\Users\hw1616\Downloads\Dr_zhou\data\carto_data\ 是数据根路径，Patient 2022_03_03里面的时间可能会变，一共有5个病人的数据，每个病人folder里都是Study 1，这个folder里面都是Export_Study-1-时间信息（当然这个里面的时间都根据这个病人采集数据的时间来定）
# -*- coding: utf-8 -*-
"""Build b041/b042/b043 _zh.jsonl for Switchboard.int (T6)."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "tools"))
import intloc  # noqa: E402

B41 = {
"Switchboard.int:1509": "第七區斷電了。快去處理。",
"Switchboard.int:1510": "把你的燈照過來這裡。我的光學鏡頭糊掉了。",
"Switchboard.int:1511": "唉——這玩意兒從來就沒正常過。",
"Switchboard.int:1512": "記憶核心燒掉了。得找幾個新的。",
"Switchboard.int:1513": "想駭進系統的那傢伙，手段還真有一套。",
"Switchboard.int:1514": "又在冒火花了。快點把它修好！",
"Switchboard.int:1515": "那台伺服器你查過了沒？",
"Switchboard.int:1516": "我們在路上了。",
"Switchboard.int:1517": "你聽到了嗎？",
"Switchboard.int:1518": "什麼？",
"Switchboard.int:1519": "你猜他想要什麼？",
"Switchboard.int:1520": "至少我們不必親眼看著。",
"Switchboard.int:1521": "震盪波好像挺喜歡把他們留在身邊。",
"Switchboard.int:1522": "你喜歡跟在震盪波旁邊打轉嗎？",
"Switchboard.int:1523": "這就是我的意思。",
"Switchboard.int:1524": "把所有火力都砸上去！",
"Switchboard.int:1525": "你怎麼可能打偏？",
"Switchboard.int:1526": "彈片盯了他一整天。他太享受這種測試過程了。",
"Switchboard.int:1527": "啊啊啊啊啊啊！！！",
"Switchboard.int:1528": "是柯博文！",
"Switchboard.int:1530": "他太強了！",
"Switchboard.int:1531": "我好像看到下面有人。",
"Switchboard.int:1532": "唉，沒什麼。伺服器就在前面。",
"Switchboard.int:1533": "不要！求求你，別傷害我！求求你、求求你、求求你！！",
"Switchboard.int:1534": "喔不，不不！求求你，快走開，求你了！！",
"Switchboard.int:1535": "我投降！我投降！我——投——降！",
"Switchboard.int:1536": "我這裡需要支援！",
"Switchboard.int:1537": "我不想被停機啊！",
"Switchboard.int:1538": "它逃出來了！",
"Switchboard.int:1539": "快呼叫增援！",
"Switchboard.int:1540": "我們要怎麼阻止它？",
"Switchboard.int:1541": "我的子彈全都被彈開了！",
"Switchboard.int:1542": "總比震盪波好。那傢伙讓我毛骨悚然。還有他那些「寵物」？",
"Switchboard.int:1543": "他擋不住！撤退！",
"Switchboard.int:1544": "我不管他們是從哪來的。只要別靠近我就好。",
"Switchboard.int:1545": "還不夠硬。昆蟲金剛把他們打趴了。",
"Switchboard.int:1546": "天王星永遠站在他那邊。就是這樣。",
"Switchboard.int:1547": "你覺得每個人都聰明得嚇人。大概是因為每個人都比你聰明吧。",
"Switchboard.int:1548": "我本來就不覺得你會。",
"Switchboard.int:1549": "音波以前的工坊。垃圾隨便丟就好。他不在乎。",
"Switchboard.int:1550": "最好趕快行動。",
"Switchboard.int:1551": "空間不夠！你可以的！",
"Switchboard.int:1552": "你——可——以——的！",
"Switchboard.int:1553": "是啊，可是他們不喜歡你！",
"Switchboard.int:1554": "拖曳纜線，發射！",
"Switchboard.int:1556": "我不想被拆成廢鐵啊！",
"Switchboard.int:1558": "狂派，進攻的時候到了——就是現在！！",
"Switchboard.int:1559": "我——就是——天王星。",
"Switchboard.int:1560": "突擊！那座橋怎麼還沒被摧毀？",
"Switchboard.int:1561": "驚喜！",
"Switchboard.int:1562": "他那支寶貝軍隊就留著吧——我會打造一支屬於自己的。",
"Switchboard.int:1563": "有了！根據這些資料日誌，震盪波最新的實驗品就在中央塔——",
"Switchboard.int:1564": "我得動作快。防禦網格撐不了多久。",
"Switchboard.int:1565": "所以——你就是那個叫鋼鎖的傢伙。",
"Switchboard.int:1567": "不愛說話是吧？",
"Switchboard.int:1568": "我知道震盪波對你和你的隊伍做了什麼。我掃描過他的日誌。",
"Switchboard.int:1569": "看起來痛苦極了。我敢說你恨不得立刻回敬他。",
"Switchboard.int:1570": "但一隻鋼鎖能怎麼辦？柯博文肯定早就放棄你了。而你笨得根本不會自己思考。",
"Switchboard.int:1571": "可悲。",
"Switchboard.int:1572": "你要向我宣誓效忠。你要聽從我的命令。作為回報，我會還你自由。",
"Switchboard.int:1573": "等等！我可以幫你！",
"Switchboard.int:1574": "放我下來！",
"Switchboard.int:1575": "我自己的決定，我自己做，突擊！",
"Switchboard.int:1576": "終於，橋被摧毀了！",
"Switchboard.int:1577": "啊啊啊！他們火力太猛了！",
"Switchboard.int:1578": "繼續開火！",
"Switchboard.int:1579": "狂派，我是天王星！任務失敗了！中止！中止！",
"Switchboard.int:1580": "突擊！？突擊！？我是天王星！我命令你立刻回答我！",
"Switchboard.int:1581": "突擊，運輸艦快到大橋了。我想你的小隊已經成功把橋摧毀了吧？",
"Switchboard.int:1582": "你到底聽得懂我在說什麼嗎？",
"Switchboard.int:1583": "要不要我說慢一點？",
"Switchboard.int:1584": "還是要我畫張圖給你？",
"Switchboard.int:1585": "點個頭就夠了。",
"Switchboard.int:1586": "腦子不太靈光，是吧？",
"Switchboard.int:1587": "你有在聽嗎？",
"Switchboard.int:1588": "這些你都跟得上嗎？",
"Switchboard.int:1589": "要我一字一句說清楚嗎？",
"Switchboard.int:1590": "是？不是？還是也許？",
"Switchboard.int:1591": "只要讓我看到一絲絲、極其微小的智慧表現——我就繼續往下說。",
"Switchboard.int:1592": "我可是在給你一筆很划算的交易。",
"Switchboard.int:1593": "你最好專心一點，那才聰明。",
"Switchboard.int:1594": "喂？我在跟你說話。",
"Switchboard.int:1595": "這個條件不會永遠有效。",
"Switchboard.int:1596": "你該明白，這件事你別無選擇。",
"Switchboard.int:1597": "喔——我真是太愛這種走不掉的聽眾了。",
"Switchboard.int:1598": "最精彩的部分我還沒說呢！",
"Switchboard.int:1599": "雄辯的藝術已經失傳了，你不覺得嗎？",
"Switchboard.int:1600": "我的耐心可不是沒有限度的。",
"Switchboard.int:1601": "我們可以好好談談這件事嗎？？",
"Switchboard.int:1602": "別打臉！別打臉！",
"Switchboard.int:1603": "我剛才只是開玩笑的！",
"Switchboard.int:1604": "我們的合作關係這樣開始實在太糟了！",
"Switchboard.int:1605": "我們重新來過，好嗎？",
"Switchboard.int:1606": "我們還是可以像理性的人一樣好好談！",
"Switchboard.int:1607": "沒必要動用這種過度的暴力！",
"Switchboard.int:1608": "好，我懂了！換你說！",
"Switchboard.int:1609": "直接告訴我你想要什麼！",
}

B42 = {
"Switchboard.int:1610": "求求你，求求你別把我壓扁！",
"Switchboard.int:1611": "你最好再考慮一下。",
"Switchboard.int:1612": "永遠別忘了，這裡由我作主，震盪波。還有，我建議你好好招待你的訪客。",
"Switchboard.int:1613": "我可沒耐心陪你懦弱，突擊！",
"Switchboard.int:1614": "繼續開火！",
"Switchboard.int:1615": "狂派，該奪回本來就屬於我們的能量晶了！",
"Switchboard.int:1616": "進攻！進攻！",
"Switchboard.int:1617": "就是那裡——博派運輸艦正載走「我的」能量晶。",
"Switchboard.int:1618": "喔，當然，突擊。「我們」的能量晶。",
"Switchboard.int:1619": "震盪波那個白痴，竟讓博派把每一滴都偷走了。幸好，我已經想好把東西「偷回來」的計畫。",
"Switchboard.int:1620": "好吧，突擊——由你來解說計畫。",
"Switchboard.int:1621": "很好——去把它辦到，戰鬥金剛！",
"Switchboard.int:1622": "你在實驗上浪費太多時間了，震盪波！",
"Switchboard.int:1623": "夠了！抽湖水！能量晶方塊可不會自己生出來！",
"Switchboard.int:1624": "說來聽聽啊！",
"Switchboard.int:1625": "聽說這裡是笨蛋們的聚集地。",
"Switchboard.int:1626": "這樣應該行得通。",
"Switchboard.int:1627": "突擊，我是天王星。到底發生什麼事？？？",
"Switchboard.int:1628": "它起飛了！那該死的東西起飛了！",
"Switchboard.int:1629": "如果有人聽得見我，就儘管聽清楚——我這就要處決你的朋友。",
"Switchboard.int:1630": "蠢材。",
"Switchboard.int:1631": "得確保沒有人活著去告發我。",
"Switchboard.int:1632": "任何可能發出警報的人，我都必須讓他閉嘴。",
"Switchboard.int:1633": "我必須在每座防禦塔引爆電磁脈衝彈，讓震盪波的防線超載。",
"Switchboard.int:1634": "這下可引來他們的注意了！",
"Switchboard.int:1635": "太好了！這波電力衝擊讓塔上所有維修通道的防護罩都失效了。",
"Switchboard.int:1636": "如果有人聽得見我，聽好了：你的死期近了。",
"Switchboard.int:1637": "你想得美！",
"Switchboard.int:1638": "熄燈了！",
"Switchboard.int:1639": "密卡登——看看我發現了什麼。",
"Switchboard.int:1640": "很有趣吧，密卡登？我竟然這麼輕鬆就打敗了你打不倒的對手。",
"Switchboard.int:1641": "藉口！我只聽到藉口，你這獨眼蠢貨！密卡登已經不在了——現在由我作主！",
"Switchboard.int:1642": "我可以從後方維修通道進去。",
"Switchboard.int:1643": "好了。第一座防禦塔倒了。還剩兩座。",
"Switchboard.int:1644": "這一擊之後，震盪波的防禦網路撐不了多久了！只剩一座塔！",
"Switchboard.int:1645": "搞定！現在，我必須讓主終端機超載！",
"Switchboard.int:1646": "這招應該管用！",
"Switchboard.int:1647": "網路恢復的速度比我預想的快。我得盡快趕到震盪波的實驗室！",
"Switchboard.int:1648": "不是那條路。",
"Switchboard.int:1649": "總是在東修西改，是吧，震盪波？",
"Switchboard.int:1650": "這測試肯定不得了。",
"Switchboard.int:1651": "狂派！密卡登死了！被他愚蠢的傲慢害死了！我，天王星，現在是你們的領袖！",
"Switchboard.int:1652": "狂派！返回基地！",
"Switchboard.int:1653": "狂派！新時代已經來臨！密卡登那些失敗都過去了！",
"Switchboard.int:1654": "戰鬥金剛，我叫你們中止！任務已經失敗了！你們算什麼東西，敢違抗我？",
"Switchboard.int:1655": "恭喜啊，突擊！就因為你不聽我的命令，你和你的戰鬥金剛在那場墜毀中毀掉了一半的能量晶存量！",
"Switchboard.int:1656": "沒有人可以用這種口氣對狂派的領袖說話！",
"Switchboard.int:1657": "把他們抓起來！",
"Switchboard.int:1658": "狂派！身為你們的領袖……我，天王星，要求所有子民絕對忠誠。",
"Switchboard.int:1659": "我下的命令，就是法律。",
"Switchboard.int:1660": "突擊和他的戰鬥金剛選擇違抗我的命令。他們選擇破壞我的法律。",
"Switchboard.int:1661": "再也沒有比違抗我直接命令更大的叛國行為！我是領袖！你們所有人都要服侍「我」！",
"Switchboard.int:1662": "我絕不容許你們任何人有一絲一毫的抗命。今晚——你們都會見識到，膽敢違抗我的人會有什麼下場！",
"Switchboard.int:1663": "那下場如此可怕、如此悽慘又羞辱，讓你們永遠都不想落到自己頭上。這就是今天的教訓。極其重要的教訓，你們應該牢牢記住，還要經常對自己複誦。",
"Switchboard.int:1664": "不服從，就是叛國。叛國，就是悽慘的下場。悽慘的下場，只要夠悽慘，什麼都有可能。我要你們好好想一想。",
"Switchboard.int:1665": "用你們那可悲的腦袋，想出你們能想到最可怕的事。現在把它乘以二。再乘以三。我說的就是那種可怕的事。",
"Switchboard.int:1666": "他那些毫無意義的恩怨都過去了！他那些蠢計畫也是！那些不過是我們這齣大戲裡一個微不足道的小註腳！",
"Switchboard.int:1667": "有人對我們能量晶的存量表達了擔憂。我向你們保證，對「我」忠誠的人，存量絕對夠用。你們對「我」的效忠，將保證你們擁有源源不絕的能量晶！",
"Switchboard.int:1668": "密卡登！？",
"Switchboard.int:1669": "你這種不可能的重生來得太晚了！狂派大軍現在效忠於我！天王星的統治已經開始了。",
"Switchboard.int:1670": "毀了他！",
"Switchboard.int:1672": "那一天早就過去了，密卡登！",
"Switchboard.int:1673": "懦夫！難道沒有人敢出來挑戰這個……這個篡位的傢伙嗎？",
"Switchboard.int:1674": "你會為這件事付出代價，密卡登！",
"Switchboard.int:1675": "密卡登讓我出醜的那一天，他總有一天會後悔。",
"Switchboard.int:1676": "等我重新掌權，午睡將成為法律。",
"Switchboard.int:1677": "嗯——真是愉快。",
"Switchboard.int:1678": "真不該賞鋼鎖那一巴掌。",
"Switchboard.int:1679": "自我提醒：別再打鋼鎖巴掌。",
"Switchboard.int:1680": "身為科學家，震盪波有時候還真能表現得像個十足的蠢蛋。他在這座廢棄的能量晶塔上浪費太多時間了。眼前就有一整片高純度能量晶的湖泊在閃閃發亮，他卻只會喃喃自語，躲在他那座該死的精煉廠裡算個沒完。有時候我真想大喊：「嘿，震盪波！今天想不想去游泳？聽說離你站的地方三公尺就有一座又大又漂亮的能量晶泳池。」",
"Switchboard.int:1681": "我說過多少次了？「時間能讓一切成真！」果然如此，果然如此。我終於得到了真正屬於我的地位。對那些為密卡登之死哀悼的人，我只說一句：征服，是從敵人的灰燼中鍛造出來的。雖然我們都是狂派，但密卡登和我，絕對是最了不起的宿敵。",
"Switchboard.int:1682": "密卡登。密卡登。密卡登。這種可悲的哀號我聽夠了。密卡登到底成就過什麼？他沒能消滅博派。他沒能交出能量晶。如果你們覺得那樣很了不起，那就等著看天王星能做出什麼吧！",
"Switchboard.int:1683": "給我的語音回憶錄記一筆。第七十九章「狂派觀點」。什麼才是領袖真正的證明？其中一項指標，想必是為他獻上的敬意有多少。而還有什麼比這座我的雕像更偉大的獻禮？這座雕像完美捕捉了我出眾的容貌、膽識與勇氣。狂派從來沒有過如此高貴英勇的領袖。",
"Switchboard.int:1684": "縱觀賽博坦歷史，領袖服飾中最具代表性的莫過於王冠。我，天王星，設計了一頂最為輝煌的王冠，用來彰顯並崇敬我的偉大。這頂王冠是我無上優越的象徵。它將時時刻刻提醒所有狂派：他們既該敬我，也該怕我。我是他們唯一的優越者。他們唯一的領袖。而這頂王冠會讓所有人知道，他們都該向我低頭。",
"Switchboard.int:1685": "語音回憶錄，第一千八百四十三章。聽聽他們歡呼。蠢貨。他們用忠誠換來一個空洞到我差點當著他們那可悲又滿是星光的眼睛笑出來的承諾。每個向天王星宣誓效忠的人都能得到無限量的能量晶？無限量的能量晶，從哪來啊，你們這些白痴？看看你們四周！你們以為這顆星球上最珍貴、最稀少的液體，會從什麼神奇排水孔裡自己流出來嗎？",
"Switchboard.int:1686": "天王星清了清喉嚨：語音回憶錄，第一千八百四十四章，修訂版。我看看。我剛才講到哪？對，讚美我那些追隨者純粹的智慧光輝。要不是他們敏銳的判斷力和直覺，他們怎麼可能開始領略天王星浩瀚的才智？對，傑出、傑出的追隨者，配上更加傑出許多的領袖……等等。等一下，就一秒鐘。這要怎麼刪掉……哪個按鈕——",
"Switchboard.int:1687": "誰敢打斷我的加冕典禮！？",
"Switchboard.int:1688": "狂派！我現在才是你們真正的領袖！我命令你們攻擊密卡登！現在！",
"Switchboard.int:1689": "突擊！你和你的戰鬥金剛被判處最嚴重的叛國罪！因此，你們將被處決，你們的機體會被回收，做成更多你們英明領袖的雕像！讓你們的下場成為榜樣，給任何膽敢違抗天王星的人看！",
"Switchboard.int:1690": "我看見震盪波把鏽海那座破塔重建起來了！真是浪費時間到了極點。",
"Switchboard.int:1691": "震盪波還在那座鏽海的塔上鑽牛角尖！他居然在卡隆這裡蓋了一座等比例複製品！無所謂。要是那座塔裡有什麼寶貝——天王星會把它們據為己有！",
"Switchboard.int:1692": "在戰爭時期，必須有真正的領袖才能確保勝利。",
"Switchboard.int:1693": "在我們偉大的卡隆城，我們狂派為理應屬於我們的榮耀而戰，而只有最偉大的人才能冠上那個稱號——「領袖」。",
"Switchboard.int:1694": "這就是為什麼我，天王星——搜索者的最高指揮官——能擁有如此顯赫的軍階。",
"Switchboard.int:1695": "集結的部隊隨時聽我差遣，急著在為我們大業效力的過程中討我歡心。而我正好有個任務要交給他們。",
"Switchboard.int:1696": "我得知，曾經威震四方的巨像鐵甲龍，其殘骸在鏽海被發現了。",
"Switchboard.int:1697": "我一刻也沒耽擱，立刻派出一名搜索者去尋找鐵甲龍。這樣的發現只會更加鞏固我的指揮權。",
"Switchboard.int:1698": "鏽海是個寸草不生的地方，很久以前我們先祖的激烈戰爭摧毀了一整座城邦，才形成了它。",
"Switchboard.int:1699": "那地區往來凶險，但我的士兵很清楚，質疑我的命令絕不是好主意。",
"Switchboard.int:1700": "如今那裡只剩一座廢料場，滿是慢慢鏽蝕解體的機殼和電路。無所謂。我的狂派必將勝利！",
"Switchboard.int:1701": "我迫不及待想看到密卡登的表情——當我把他那「冠軍」的殘骸呈到他面前的時候。",
"Switchboard.int:1702": "這是什麼？！一隊博派拾荒者？",
"Switchboard.int:1703": "看來對鐵甲龍殘骸中那些動力核心感興趣的，不只有我們狂派。",
"Switchboard.int:1704": "博派的事我稍後再處理。現在，我的副官雷公才剛回報發現了我們的目標。",
"Switchboard.int:1705": "鐵甲龍的骸骨機殼一動也不動地懸在毒酸之海與兇猛掠食者之上。",
"Switchboard.int:1706": "一切照計畫進行。我的間諜搶先發現了鐵甲龍！我們會重新集結，策劃取出他的能量晶核心。",
"Switchboard.int:1707": "一群笨手笨腳的蠢貨！一名博派飛行員發現了我的間諜！我必須盡快行動，免得這地方被博派的走狗給塞滿。",
"Switchboard.int:1708": "從我的私人儲備裡漏一點黑暗能量晶到廢液池裡，效果應該剛好足以把垃圾變成兵。",
"Switchboard.int:1709": "沒過多久，數十具被摧毀的賽博坦人殘骸在我的力量下動了起來，衝上前去迎戰博派巡邏隊。",
}

B43 = {
"Switchboard.int:1710": "戰鬥開始了！我的手從四面八方進攻，設法擾亂並拖延敵人，好讓我們取出我們來取的東西。",
"Switchboard.int:1711": "但那些該死的博派不會輕易放棄。他們的武器開始削弱我那些活化的傀儡兵。該改變戰術了。",
"Switchboard.int:1712": "我們僅存的狂派懲罰者之一被派了出去。他一揮手，就把博派打得像廢鐵屑一樣四處飛散。",
"Switchboard.int:1713": "該死！柯博文來了，還帶來了更多博派士兵！狂派，向我集合！我們得動作快。",
"Switchboard.int:1714": "通知機動指揮站。啟動二號攻擊序列！消滅那些博派！",
"Switchboard.int:1715": "火力繼續集中打那些空中部隊。博派的兵力正在空中集結。他們……他們衝著鐵甲龍去了！",
"Switchboard.int:1716": "先古在上，博派竟然在移動地面！狂派小心！一座隱藏的博派基地正從鏽海升起！",
"Switchboard.int:1717": "這種規模的火力我們擋不住。所有狂派，撤退！撤退並重新集結！",
"Switchboard.int:1718": "博派或許以為這回合他們贏了，但他們會用性命為這份狂妄付出代價。",
"Switchboard.int:1719": "他們或許搶到了鐵甲龍的機殼，但我的偵察兵在戰鬥中取得了他核心的一大部分。",
"Switchboard.int:1720": "回到基地後，我可以分析這些核心樣本，不僅能追蹤鐵甲龍的殘骸，還能用他一部分的火種，為我們的大業打造一件更強大的武器。",
"Switchboard.int:1721": "一件會讓博派後悔自己曾與天王星為敵的武器——所有空中軍團的最高指揮官！",
"Switchboard.int:1722": "準備黑暗能量晶干擾砲，瞄準最近的博派聚落。為了賽博坦……開火！！！",
"Switchboard.int:1723": "沒錯！所有人都將在我面前倒下！",
"Switchboard.int:1724": "你會為這件事深深後悔！",
"Switchboard.int:1726": "加快速度！",
"Switchboard.int:1727": "我們正在處理，天王星！",
"Switchboard.int:1728": "動作快，爆炸，絕對別跟丟那艘運輸艦！",
"Switchboard.int:1729": "旋風，我是突擊！趕到橋上把它炸掉，別讓博派運輸艦過去！",
"Switchboard.int:1730": "聽到了嗎，天王星？不准從空中進攻！",
"Switchboard.int:1731": "轟天雷，把主砲上線。",
"Switchboard.int:1732": "旋風，你得快點！那座橋現在就得倒！",
"Switchboard.int:1733": "旋風！運輸艦已經到橋上了！最後那根支柱情況如何？",
"Switchboard.int:1734": "旋風！加快動作！",
"Switchboard.int:1735": "等等？什麼！？天王星，爆炸親眼看過他們的防禦。運輸艦的砲火會把你打成碎片！",
"Switchboard.int:1736": "開到運輸艦的下腹部，看看能不能找到裝甲的縫隙。",
"Switchboard.int:1737": "別管那些屠殺。快點行動，詐騙！",
"Switchboard.int:1738": "詐騙，打它的後輪。想辦法讓它慢下來。",
"Switchboard.int:1739": "好主意！把四顆輪子全打掉，動作快……我偵測到正前方有酸池。",
"Switchboard.int:1740": "戰鬥金剛正在追擊！",
"Switchboard.int:1741": "詐騙，把那幾門防空砲打掉！我得把登陸艦開近一點！",
"Switchboard.int:1742": "中止！？你在開玩笑吧，天王星！我們癱瘓運輸艦只是遲早的事！",
"Switchboard.int:1743": "詐騙，第一門防空砲解決了沒？",
"Switchboard.int:1744": "別再瞎混了，詐騙，用你的推進器！",
"Switchboard.int:1745": "我就知道他們會來這招！我們已經在路上了！",
"Switchboard.int:1746": "我們得拿下這艘船！戰鬥金剛——合體成混天豹！",
"Switchboard.int:1747": "要讓那塊破銅爛鐵浮起來，大概得耗掉不少能量。",
"Switchboard.int:1748": "轟天雷的砲擊應該能摧毀橋下的支柱！進入位置，開始砲轟！",
"Switchboard.int:1749": "收到，轟天雷。支柱上肯定加了額外護盾。旋風——進去把它關掉。",
"Switchboard.int:1750": "旋風，我們那位無畏的領袖愈來愈不耐煩了。",
"Switchboard.int:1751": "旋風！轟天雷！給我閉嘴！那座橋必須斷線——就是現在！",
"Switchboard.int:1752": "白痴！爆炸、詐騙——該來收拾這團爛攤子了。",
"Switchboard.int:1753": "詐騙——運輸艦所有注意力都朝天上去了。繞到它的底盤，找出我們能利用的弱點！",
"Switchboard.int:1754": "你不是該說「我們的」能量晶嗎，天王星？",
"Switchboard.int:1755": "你是說「我們」。",
"Switchboard.int:1756": "戰鬥金剛——聽好！我們要把運輸艦從主幹道逼開，引進天王星率領的空中伏擊。做法是摧毀這一區的橋樑。",
"Switchboard.int:1757": "詐騙，我要你在這一帶巡邏，解決任何可能暴露我們行蹤的博派斥候。",
"Switchboard.int:1758": "爆炸、旋風，你們得在這座峽谷裡開出一條通往橋樑的捷徑。",
"Switchboard.int:1759": "轟天雷會搭登陸艦隨後跟上，炸掉支柱把橋弄垮。",
"Switchboard.int:1760": "運輸艦一改道，我們就加入天王星的伏擊，奪回屬於我們的東西。",
"Switchboard.int:1761": "記住，我們的時間和能量晶都有限。去把它辦成。",
"Switchboard.int:1762": "旋風！我們快沒時間了。現在就趕到那座橋！",
"Switchboard.int:1763": "動作再快點！我們得在運輸艦過橋前把橋弄垮！",
"Switchboard.int:1764": "最後一根支柱。它應該跟你先前摧毀的那幾根長得一樣。",
"Switchboard.int:1765": "試試你的抓鉤，詐騙。",
"Switchboard.int:1766": "小心，詐騙！那酸液會把你活活溶掉！",
"Switchboard.int:1767": "注意，詐騙！更多博派過來了！",
"Switchboard.int:1768": "詐騙，你快沒路了！要攔下這艘運輸艦，你最好現在就動手！",
"Switchboard.int:1769": "運輸艦停下來了，可是……",
"Switchboard.int:1770": "詐騙，把那台執法者解決掉！",
"Switchboard.int:1771": "天王星，我們有麻煩了！運輸艦在變形！",
"Switchboard.int:1772": "詐騙，你應該可以從運輸艦外側的走道接近那些防空砲。",
"Switchboard.int:1773": "專心點，詐騙！",
"Switchboard.int:1774": "有兩門，天才！繞到後面去打另一門！",
"Switchboard.int:1775": "跳上登陸艦，操作那門砲！看看他們的護盾擋不擋得住這個。",
"Switchboard.int:1776": "詐騙！現在就把那門砲打掉，不然它會先把我們打掉！",
"Switchboard.int:1777": "自己搞定，旋風！",
"Switchboard.int:1778": "總算來了，旋風！",
"Switchboard.int:1779": "我們再挨一記那種攻擊就完了，詐騙！",
"Switchboard.int:1780": "幹得好，詐騙！",
"Switchboard.int:1781": "看看誰回來了！",
"Switchboard.int:1782": "怎麼樣，午睡睡得舒服嗎？",
"Switchboard.int:1783": "轟天雷，他醒過來了……",
"Switchboard.int:1784": "它起飛了！那該死的東西起飛了！",
"Switchboard.int:1785": "把這當成是在鼓勵你：快點給我動作！",
"Switchboard.int:1786": "把這當成是在暗示你：快點給我動作！",
"Switchboard.int:1787": "這是他們在告訴你：快點給我動作！",
"Switchboard.int:1789": "旋風！爆炸！抓住飛行控制桿！",
"Switchboard.int:1792": "大家都沒事吧？",
"Switchboard.int:1793": "你在開玩笑嗎，天王星？博派早就會把它全部搶走了！我小隊救回來的，是你從一開始就搞砸的行動！",
"Switchboard.int:1794": "這下讓他們見識到了，密卡登！",
"Switchboard.int:1795": "你要我們追上去——把他解決掉嗎？",
"Switchboard.int:1796": "是的，密卡登大人。",
"Switchboard.int:1797": "長官，計畫是什麼？",
"Switchboard.int:1798": "我們要去哪裡，密卡登？",
"Switchboard.int:1800": "天王星這次可捅了婁子。他還要告我們？搞得好像整件事都是我們的錯？那傢伙能噴出這麼多廢話還不會乾掉，真是科學奇蹟。",
"Switchboard.int:1801": "數千個大週期以來，最高議會與賽博坦所謂的菁英階層對自由的壓制之深，彷彿整個賽博坦社會都壓在個人的背上。面對這樣的處境，革命不僅無可避免，更是美麗的。",
"Switchboard.int:1802": "和平將透過戰爭達成，別無他途。聽到這句如此優雅表達的簡單真理，是我第一次真正注意到那位名叫密卡登的競技鬥士。和大多數狂派一樣，在密卡登開始穩步攀向榮耀之前，我就對競技場感到一股莫名的吸引力。我們被拉向競技場，彷彿暴力本身在向我們招手。當然，確實如此。最高議會，甚至柯博文本人，都因此而低估了密卡登。他們相信是他創造了革命。事實正好相反。是革命創造了密卡登。",
"Switchboard.int:1803": "僅僅經過短短幾個週期——比起賽博坦人承受的千年壓迫，那只像一奈秒——現狀就被摧毀了。柯博文和他那些愚蠢的博派仍持續抵抗歷史的浪潮，在揮之不去的妄想中苦苦掙扎，以為他們能一手扭轉時間的方向。自由之爭已經勝利。這場革命將是永久的。",
"Switchboard.int:1804": "嘿，旋風——現在就放出你的衝擊波！",
"Switchboard.int:1805": "爆炸，你的狀況如何？",
"Switchboard.int:1807": "不是……囚犯……",
"Switchboard.int:1808": "我——就——是——鋼鎖！",
"Switchboard.int:1809": "鋼鎖……不怕。",
"Switchboard.int:1810": "摧毀！",
"Switchboard.int:1811": "吼啊啊啊啊……昆蟲——金……剛……",
}

BATCHES = {"b041": B41, "b042": B42, "b043": B43}
ALL = set()
for b, d in BATCHES.items():
    ALL.update(d)


def check(batch, todo, zh):
    problems = []
    ids = [r["id"] for r in todo]
    if set(zh) - set(ids):
        problems.append("extra ids: %s" % sorted(set(zh) - set(ids)))
    for r in todo:
        i, s = r["id"], r["source"]
        if i not in zh:
            problems.append("missing %s" % i)
            continue
        z = zh[i]
        if not z or z != z.strip():
            problems.append("%s: empty/space" % i)
        if z == s:
            problems.append("%s: identical" % i)
        if not intloc.sig_equal(intloc.signature(s), intloc.signature(z)):
            problems.append("%s: sig mismatch" % i)
        if '"' in z:
            problems.append("%s: ascii double quote" % i)
        if re.search(r"[\u4e00-\u9fff][,.;:!?]", z) or re.search(r"[,.;:!?][\u4e00-\u9fff]", z):
            problems.append("%s: halfwidth punct next to CJK" % i)
        if "\n" in z or "\r" in z:
            problems.append("%s: raw newline" % i)
        if re.search(r"[<>{}\[\]`%]", z):
            problems.append("%s: risky ascii char" % i)
    return problems


def main():
    bad = 0
    for batch, d in BATCHES.items():
        todo = [json.loads(l) for l in open(os.path.join(HERE, batch + "_todo.jsonl"), encoding="utf-8") if l.strip()]
        p = check(batch, todo, d)
        if p:
            bad += 1
            print(batch, "PROBLEMS")
            for x in p:
                print("  -", x)
    if bad:
        return 1
    for batch, d in BATCHES.items():
        todo = [json.loads(l) for l in open(os.path.join(HERE, batch + "_todo.jsonl"), encoding="utf-8") if l.strip()]
        out = os.path.join(HERE, batch + "_zh.jsonl")
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            for r in todo:
                f.write(json.dumps({"id": r["id"], "zh": d[r["id"]]}, ensure_ascii=False) + "\n")
        print("wrote", batch, len(todo))
    return 0


sys.exit(main())

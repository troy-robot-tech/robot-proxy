#ifndef INCLUDE_API_NRC_INTERFACE_DEFINE_H_
#define INCLUDE_API_NRC_INTERFACE_DEFINE_H_

#include <string>
#include <vector>

#if	defined(_WIN32) || defined(WIN32)   //windows
#define EXPORT_API __declspec(dllexport)
#else
#define EXPORT_API
#endif

const int robotNum = 1;
typedef int SOCKETFD;

enum Result {
    EXCEPTION = -5,
    OPERATION_NOT_ALLOWED = -4,
    PARAM_ERR = -3,
    DISCONNECT = -2,
    RECEIVE_FAILED = -1,
    SUCCESS = 0
};


enum RobotType {
    NOTYPE = 0,
    SIX_AXLE_GENERAL = 1,
    FOUR_AXLE_SCARA,
    FOUR_AXLE_STACK,
    FOUR_AXLE_GENERAL,
    ONE_AXLE_GENERAL,
    FIVE_AXLE_GENERAL,
    SIX_AXLE_ONE_GENERAL,
    TWO_AXLE_SCARA,
    THREE_AXLE_SCARA,
    THREE_AXLE_ANGLE,
    THREE_AXLE_ABNORMITY,
    SEVEN_AXLE_GENERAL,
    FOUR_AXLE_SCARA_ABNORMITY,
    FOUR_AXLE_PALLET_1,
    SIX_AXLE_SPRAY,
    FOUR_AXLE_ANGLE,
    FOUR_AXLE_POLAR_ABNORMITY,
    SIX_AXLE_ABNORMITY,
    GANTRY_WELD,
    R_DELTA,
    R_WINE_CHAMFER,
    R_GANTRY_WELD_2_,
    R_GENERAL_5S_COLLABORATIVE_,
    FOUR_AXLE_SCARA_ABNORMITY_3_
};


enum ServoStatus {
	stop = 0,
	ok = 1,
	error = 2,
	running = 3
};

//NRC系统变量值类型
enum class ParaType {
	data = 0 ,//数值型
	varINT,  //"I00xx"类型
	varDOUBLE,	//"D00xx"类型
	varBOOL,	//"B00xx"类型
	varGINT,	//"GI00xx"类型
	varGDOUBLE,	//"GD00xx"类型
	varGBOOL,	//"GB00xx"类型
};

//NRC系统变量
struct Variant {
	ParaType varType = ParaType::data; //值类型
	double varValue = 0;  //valueType类型为Data_自定义时,需要自己填值
	std::string varName = "I001";	//valueType类型不是Data 时的参数值
	Variant(ParaType type, double data,std::string varname) : varType(type),varValue(data),varName(varname){};
	void setData(ParaType type, double data,std::string varname = "") {
		varType = type;
		varValue = data;
		varName = varname;
	}
};

enum class PosType {
	data = 0,    //自定义数组
    PType = 1,
    E_TYPE = 2,
    RP_TYPE = 3,
    AP_TYPE = 4,
	GPType = 5,  //系统内置的全局点位 GP001 只含机器人本体的点位
	GEType = 6   //系统内置的全局点位 GE001 含外部轴的机器人点位
};

//移动指令参数  单独的Movj只能使用数值   作业文件只支持使用变量   
struct MoveCmd {
	PosType targetPosType;
	std::vector<double> targetPosValue; //如果posType=PosType::data 为自定义数组,需要设置该向量值,前7位为本体值，后7位为外部轴
	std::string targetPosName; //如果posType为内置点位,需要设置该值,如 posType=PosType::GPType;posName=“GP0001”;
    int coord;
	double velocity;
	double acc;
	double dec;
	int pl;
	int time;
	int toolNum;
	int userNum;
    int posidtype; //0:P GP 一级变量类型 1:P[I001] GP[i001] 二级变量类型
    int configuration; //形态
	MoveCmd() : targetPosType(PosType::data),targetPosValue(7),targetPosName("GP0001")
	,coord(0),velocity(50),acc(50),dec(50),pl(0),time(0),toolNum(0),userNum(0),posidtype(0),configuration(0){ }
};

struct ToolParam {
    double X;                       //X轴偏移方向
    double Y;                       //Y轴偏移方向
    double Z;                       //Z轴偏移方向
    double A;                       //绕A轴旋转
    double B;                       //绕B轴旋转
    double C;                       //绕C轴旋转
    double payloadMass;             //负载质量
    double payloadInertia;          //负载惯性
    double payloadMassCenter_X;     //负载质心X
    double payloadMassCenter_Y;     //负载质心Y
    double payloadMassCenter_Z;     //负载质心Z
};

struct WaveParam {
    int type;                       //摆法方式 0 1 2 3 正弦摆 Z字形 圆形摆 外部轴定点摆
    double swingFreq;               //摆动频率
    double swingAmplitude;          //摆动幅度
    double radius;                  //半径
    double LTypeAngle;              //L型角度
    bool moveWhenEdgeStay;          //边缘停留
    double leftStayTime;            //左停留时间
    double rightStayTime;           // 右停留时间
    int initialDir;                 //初始方向
    double horizontalDeflection;    //水平偏转
    double verticalDeflection;      //垂直偏转
};

struct RobotDHParam 
{
    double L1;
    double L2;
    double L3;
    double L4;
    double L5;
    double L6;
    double L7;
    double L8;
    double L9;
    double L10;
    double L11;

    std::string Couple_Coe_1_2;
    std::string Couple_Coe_2_3;
    std::string Couple_Coe_3_2;
    std::string Couple_Coe_3_4;
    std::string Couple_Coe_4_5;
    std::string Couple_Coe_4_6;
    std::string Couple_Coe_5_6;

    double dynamicLimit_max;
    double dynamicLimit_min;


    double pitch;//螺距
    double sliding_lead_value;//滑动电动缸导程,酒槽机型用
    double uplift_lead_value;//顶升电动缸导程,酒槽机型用
    double spray_distance;//喷料距离,酒槽机型用

    double threeAxisDirection;//3轴方向
    double fiveAxisDirection;//五轴方向

    double twoAxisConversionRatio;
    double threeAxisConversionRatio;
    double amplificationRatio;

    double conversionratio_x;
    double conversionratio_y;
    double conversionratio_z;

    int upsideDown;

    RobotDHParam()
    {
        L1 =0;
        L2=0;
        L3=0;
        L4=0;
        L5=0;
        L6=0;
        L7=0;
        L8=0;
        L9=0;
        L10=0;
        L11=0;
        Couple_Coe_1_2="0";
        Couple_Coe_2_3="0";
        Couple_Coe_3_2="0";
        Couple_Coe_3_4="0";
        Couple_Coe_4_5="0";
        Couple_Coe_4_6="0";
        Couple_Coe_5_6="0";

        pitch=0;
        spray_distance = 0;
        threeAxisDirection = 0;
        fiveAxisDirection=0;
        uplift_lead_value = 0;
        sliding_lead_value = 0;
        dynamicLimit_max= 0;
        dynamicLimit_min= 0;

        twoAxisConversionRatio= 0;
        threeAxisConversionRatio= 0;
        amplificationRatio= 0;

        conversionratio_x= 0;
        conversionratio_y= 0;
        conversionratio_z= 0;

        upsideDown =0;
    }
};

struct RobotJointParam {
    double reducRatio;          //减速比
    int encoderResolution;      //编码器位数
    double posSWLimit;          //轴正限位
    double negSWLimit;          //轴反限位
    double ratedRotSpeed;       //电机额定正转速
    double ratedDeRotSpeed;     //电机额定反转速
    double maxRotSpeed;         //电机最大正转速
    double maxDeRotSpeed;       //电机最大反转速
    double ratedVel;            //额定正速度
    double deRatedVel;          //额定反速度
    double maxAcc;              //最大加速度
    double maxDecel;            //最大减速度
    int direction;              //模型方向，1：正向，-1：反向
};

struct ArcParam {
    double weldVoltage = 0;           //焊接电压 范围[-1000,1000]V
    double weldCurrent = 0;           //焊接电流 范围[0,1000]A
    double arcOnCurrent = 0;          //起弧电流 范围[0,1000]A
    double arcOnVoltage = 0;          //起弧电压 范围[-1000,1000]V
    double arcOnTime = 0;             //起弧时间 范围[0,5]S
    bool arcOnRampEnable = false;     //起弧渐变 0:未使能 1:使能
    int arcOnRampMode = 0;            //起弧方式 时间渐变
    double arcOnRampTime = 0;         //起弧渐变时间 范围[0，100000]ms
    double arcOffCurrent = 0;         //收弧电流 范围[0,1000]A
    double arcOffVoltage = 0;         //收弧电压 范围[-1000,1000]V
    double arcOffTime = 0;            //收弧时间 范围[0,5]S
    bool arcOffRampEnable = false;    //收弧渐变 0:未使能 1:使能
    int arcOffRampMode = 0;           //收弧方式 时间渐变
    double arcOffRampTime = 0;        //收弧渐变时间 范围[0，100000]ms
};

struct WeldState {
    int pistolSwitch = 0;         //焊枪开关  -1:未使能 0:错误 1:使能
    int arcingSuccess = 0;        //引弧成功  -1:未使能 0:错误 1:使能
    int handWireFeed = 0;         //手动送丝  -1:未使能 0:错误 1:使能
    double weldCurrent = 0;       //焊接电流
    double weldVoltage = 0;       //焊接电压
    double weldTime = 0;          //焊接时间
    double weldPWM = 0;           //焊接占空比
};

struct VisionParam {
    struct CameraList {
        std::string currentName;
        int listNum;          
        CameraList()
        : currentName("customize"), listNum(0) {}
    } cameraList;

    struct Protocol {
        std::string addDataInitialPara; // 附加数据初始参数
        int addDataNum;                 // 附加数据数量
        int angleUnit;                  // 角度单位
        std::string endMark;           // 结束标志
        std::string failFlag;          // 失败标志
        std::string frameHeader;       // 帧头
        bool hasTCS;                   // 是否有TCS
        bool hasUCS;                   // 是否有UCS
        std::string separator;         // 分隔符
        bool singleTarget;             // 单目标
        std::string successFlag;       // 成功标志
        int timeOut;                   // 超时时间
        int type;                      // 类型

        Protocol()
        : addDataInitialPara("GD001"), addDataNum(0), angleUnit(1), endMark("$"), failFlag("NG"),
          frameHeader(""), hasTCS(false), hasUCS(false), separator(","), singleTarget(true),
          successFlag("OK"), timeOut(30), type(1) {}
    } protocol;

    struct Socket {
        std::string IP;            // IP地址
        int cameraDataType;      // 相机数据类型
        int portNum;               // 端口号
        int portOne;               // 端口1
        int portTwo;               // 端口2
        bool server;               // 是否为服务器

        Socket()
        : IP("192.168.1.120"), cameraDataType(0), portNum(1), portOne(5050), portTwo(5051), server(true) {}
    } socket;

    struct Trigger {
        int IOPort;             // IO端口
        int duration;           // 持续时间
        int intervals;          // 间隔时间
        int triggerMode;        // 触发模式 1 IO  2 Ethercat
        bool triggerOnce;       // 单次触发
        std::string triggerStr; // 触发字符串
        Trigger()
        : IOPort(0), duration(1000), intervals(35), triggerMode(2), triggerOnce(true), triggerStr("TRG") {}
    } trigger;

    int userCoordNum;  // 用户坐标编号

    VisionParam() : userCoordNum(0) {}
};

struct VisionRange {
    std::string maxX;  // 最大X坐标
    std::string maxY;  // 最大Y坐标
    std::string maxZ;  // 最大Z坐标
    std::string minX;  // 最小X坐标
    std::string minY;  // 最小Y坐标
    std::string minZ;  // 最小Z坐标
    VisionRange():maxX(""), maxY(""), maxZ(""), minX(""), minY(""), minZ(""){}
};

struct VisionPositionParam {
    struct Position {
        int angleDirection;          // 视角方向（角度）
        std::string cameraData;      // 相机数据
        std::vector<double> cameraPoint;   // 相机点位
        std::vector<double> datumPoint;    // 参考点位
        std::vector<double> datumPointDeg; // 参考点位（角度）
        struct Excursion {
            double Xexcursion;       // X轴偏移
            double Yexcursion;       // Y轴偏移
            double Zexcursion;       // Z轴偏移
            double angle;           // 角度

            Excursion() : Xexcursion(0.0), Yexcursion(0.0), Zexcursion(0.0), angle(0.0) {}
        } excursion;
        int recvPointsType;          // 接收点类型
        std::string sampleData;      // 样本数据
        double scale;                // 比例

        Position() 
        : angleDirection(-1), cameraData(""), cameraPoint(14, 0.0), datumPoint(14, 0.0), 
          datumPointDeg(14, 0.0), recvPointsType(0), sampleData("x,y,Rz,h,$"), scale(1.0) {}
    } position;
    struct Protocol {
        int type;                    // 协议类型
        Protocol() : type(0) {}
    } protocol;
    VisionPositionParam() : position(), protocol() {}
};


struct VisionCalibrationData {

    struct CalibrationPoint {
        std::vector<double> pixel_pos;         // 像素位置
        std::vector<double> pixel_pos_deg;     // 像素位置（角度）
        std::vector<double> robot_pos;         // 机器人位置
        std::vector<double> robot_pos_deg;     // 机器人位置（角度）

        CalibrationPoint()
        : pixel_pos(7, 0.0), pixel_pos_deg(7, 0.0), robot_pos(7, 0.0), robot_pos_deg(7, 0.0) {}
    };

    struct Calibration {
        bool calibrated;                       // 是否已校准
        std::vector<CalibrationPoint> point;   // 校准点
        int point_num;                         // 点的数量

        void addCalibrationPoint(const CalibrationPoint& pos) {
            point.push_back(pos);
        }

        CalibrationPoint getPoint(int index) const {
            if (static_cast<size_t>(index) < point.size() && index >= 0) {
                return point[index];
            }
            return VisionCalibrationData::CalibrationPoint();
        }

        Calibration(int num_points = 6) : calibrated(false), point_num(num_points) {
            // 确保点数在合理范围内
            if (point_num < 6) point_num = 6;
            else if (point_num > 30) point_num = 30;
        }
    };

    int visionNum;                         // 视觉编号
    Calibration calibration;               // 校准数据

    VisionCalibrationData(int num_points = 6)
    : visionNum(0), calibration(num_points) {}  
};

enum LogicType
{
	EQUAL_TO = 1,   //  ==
	LESS,           //  <
	GREATER,        //  >
	LESS_EQUAL,     //  <=
	GREATER_EQUAL,  //  >=
	NOT_EQUAL_TO  
};
struct ParaGroup {
	double data; //数值型给这个赋值
	int secondvalue;  //变量型是否存在二级变量 1存在 0不存在 例如 "DOUT[I001]" 这种填1  
	int value; //0 数值型  1变量型
	std::string varname; //变量型给这个写变量名 例如 "I001" , "DOUT[I001]"
    ParaGroup()
    : data(0.0), secondvalue(0), value(0), varname("") {}
};

struct Condition {
    std::string desValue;
    std::string key;
	LogicType logicType;
	ParaGroup paraGroupOne;
	ParaGroup paraGroupTwo;
	Condition()
	: desValue("0"), key("I001"), logicType(EQUAL_TO), paraGroupOne(), paraGroupTwo(){}
};

struct IOCommandParams {
    std::string groupType;    // 设置输出路数 可选路数 OT#:1路输出 OGH#:4路输出 OG#：8路输出
    int errorHanding;         // 0:输出值保存 1:计时结束停止
    ParaGroup paraGroupNum;   // 设置输出IO版和输出组号 选择OT# 范围[1,16] 选择OGH# 范围[1,16] 选择OG# 范围[1,8]
    ParaGroup paraGroupTime;  // 时间 [0,9999]S
    ParaGroup paraGroupValue; // 输出值 选择OT# 端口范围1 选择OGH# 端口范围[1,4] 选择OG# 范围[1,8]
                              // 勾选端口1:1 端口2:2 端口3:4 端口4:8 端口5:16 端口6:32 端口7:64 端口8:128
                              // 例如勾选端口1和端将口2和端口3 输入 :7
};

struct AlarmdIO {
    int msgType;            // 消息类型 0：普通消息，1：警告消息，2：错误消息, 22.07没有此参数，全部设为 0 即可
    int value;              // IO有效参数设置(0/1)
    int enable;             // 使能设置(0/1)
    std::string msg;        // 消息内容
};

struct RemoteProgram {
    int port;       // 远程程序端口绑定
    int value;      // 使用远程IO功能时有效参数(0/1),使用远程状态提示功能时有效参数(0/1/2)
};

struct RemoteControl {
    int clearStashPort;     // 清除断电保持数据绑定端口
    int faultResetPort;     // 清除报警端口
    int pausePort;          // 暂停端口
    int startPort;          // 启动端口
    int stopPort;           // 停止端口

    int clearStashValue;    // 清除断电保持数据端口的有效参数(0/1),与clearStashPort相对应
    int faultResetValue;    // 清除报警端口的有效参数(0/1),与faultResetPort相对应
    int pauseValue;         // 暂停端口的有效参数(0/1),与pausePort相对应
    int startValue;         // 启动端口的有效参数(0/1),与startPort相对应
    int stopValue;          // 停止端口的有效参数(0/1),与stopPort相对应

    std::vector<RemoteProgram> program; // 远程程序端口设置,详见 RemoteProgram
};

struct RemoteProgramSetting {
    std::string job;        // 远程程序选择
    int times;              // 远程程序运行次数
};

struct PositionData
{
   std::string key;//变量名  AP0001 
   std::vector<double> posData;  //坐标数据 长度7
   int coord;  // 0关节  1直角  2工具  3用户 
   int toolNum;
   int userNum;
   PosType type; // 参考PosType根据变量名选择 AP是4

    PositionData()
    : key(""), coord(0), toolNum(0), userNum(0), type(PosType::data)
    {
    }
   PositionData(const std::string& key, const std::vector<double>& posData, int coord, int toolNum, int userNum)
    : key(key), posData(posData), coord(coord), toolNum(toolNum), userNum(userNum), type(determineType(key))
    {
    }
private:
    static PosType determineType(const std::string& key)
    {
        if (key.substr(0, 1) == "P") {
            return PosType::PType;
        }
        return PosType::data; 
    }
};

struct SafeIO {
    int quickStopPort1;     // 紧急停止端口1
    int quickStopPort2;     // 紧急停止端口2
    int quickStopValue1;    // 紧急停止参数1(0/1)
    int quickStopValue2;    // 紧急停止参数2(0/1)
    bool quickStopEnable;   // 紧急停止使能
    bool quickStopShied1;   // 屏蔽紧急停止1
    bool quickStopShied2;   // 屏蔽紧急停止2
    double quickStopTime;   // 快速停止时间，单位 毫秒(ms) 范围 [50,100]
    int quickStopShiedTime; // 屏蔽紧急停止时间， 单位 秒(s)

    int screenPort1;        // 安全光幕端口1
    int screenPort2;        // 安全光幕端口2
    int screenValue1;       // 安全光幕参数1(0/1)
    int screenValue2;       // 安全光幕参数2(0/1)
    bool screenEnable;      // 安全光幕使能
};

struct ConveyorBasicParams
{
    int conveyorID;                             // 输送带ID
    double compensation_encoderVal;              // 补偿编码器值
    double compensation_time;                    // 补偿时间
    int conveyor_encoderDirection;                // 输送带编码器方向
    double conveyor_encoderResolution;            // 输送带编码器分辨率
    double conveyor_encoderValue;                 // 输送带编码器当前值
    double conveyor_maxEncoderVal;                // 输送带最大编码器值
    double conveyor_minEncoderVal;                // 输送带最小编码器值
    int conveyor_posRecordMode;                   // 输送带位置记录模式
    double conveyor_speed;                        // 输送带速度
    int conveyor_userCoord;                       // 用户坐标系
    int track_height;                             // 轨道高度
    int track_on_run_mode_with_target_overrun;    // 轨道运行模式与目标超限
};

struct ConveyorIdentificationParams
{
    int conveyorID;                                  // 输送带ID
    int detectSrc_DI_capturePos;                     // 捕获位置
    std::string detectSrc_globalVar;                 // 全局变量
    int detectSrc_type;                              // 检测源类型
    int detectSrc_visionID;                          // 视觉ID
    int detectSrc_vision_io_filter_type;             // 视觉IO过滤类型
    int detectSrc_vision_latch_encoder_value_type;   // 视觉锁存编码器值类型
    std::string identification_communication;        // 识别通信
    int identification_sensorTrg;                    // 识别传感器目标
    int identification_type;                          // 识别类型
};

struct ConveyorSensorParams
{
    int conveyorID;                                   // 输送带ID
    double sensorPosDeg_A;                            // A轴角度
    double sensorPosDeg_B;                            // B轴角度
    double sensorPosDeg_C;                            // C轴角度
    double sensorPosDeg_X;                            // X轴角度
    double sensorPosDeg_Y;                            // Y轴角度
    double sensorPosDeg_Z;                            // Z轴角度
};


struct ConveyorTrackRangeParams
{
    int conveyorID;                                   // 输送带ID
    double position_receLatestPos;                    // 最迟到接收位置
    double position_trackRangeXMax;                   // 轨道范围X最大
    double position_trackRangeYMax;                   // 轨道范围Y最大
    double position_trackRangeYMin;                   // 轨道范围Y最小
    double position_trackRangeZMax;                   // 轨道范围Z最大
    double position_trackRangeZMin;                   // 轨道范围Z最小
    double position_trackStartXPoint;                 // 轨道起始X点
};

struct ConveyorWaitPointParams
{
    int conveyorID;                                   // 输送带ID
    double delayDetectTime;                           // 延迟检测时间
    bool isWait;                                      // 是否等待
    std::vector<double> pos;                          // 位置数组
};

struct ErrorMessageModel
{
    int messageType;
    std::string message;
    int messageCode;
};
#endif /* INCLUDE_API_NRC_INTERFACE_DEFINE_H_ */




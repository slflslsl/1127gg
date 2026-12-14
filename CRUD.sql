1. 7844번 사원과 같은 부서에서 일하는 직원들을 찾아라.

이렇게 찾아가면서 구해도 되지만, 
풀이과정 ex)

select *
from emp

select deptno AS "부서번호"   -- A 쿼리
from emp
where empno = 7844;

select *                     -- B 쿼리
from emp
where deptno = 30;

매번 이렇게 찾아가는 건 피곤하니,
두 쿼리를 합치는 거임(A쿼리와 B쿼리를 합침)

-- ☆ 7844번이라는 질문에 이미 들어있어서 알고 있는 A쿼리는 안에 넣고,
-- ☆ 찾아야되는, 정답인 모르는 수였던 30을 구하는 B쿼리는 밖에 둔다.

풀이과정 ex)

select *
from emp
where deptno = (                      -- b
	select deptno               
	from emp
	where empno = 7844                 -- a
);

--------------------------------
1) 결과가 하나만 나올 때 (단일행 서브쿼리)
결과가 하나만 나와서 =, <. > 등등의 비교 연산자가 사용 가능한 거임

풀이과정 ) 

A 쿼리
select height
from student
where studno = 9611

B 쿼리
select *
from student
where height < 182;

B 밖
A 안

select *
from student
where height < (
		select height
		from student
		where studno = 9611);

2) 결과가 여러개 나올 때 (다중행 서브쿼리)

ex) 전 학년 다 따져봐서 가장 몸무게가 많이 나가는 사람을 찾는 방법

select max(weight)
from student

ex) 학년별 최대 몸무게를 조회하면
select MAX(weight)
from student
group by grade;

select *
from
emp2

select emp_type
from emp2

select pay
from emp2

select name, emp_type, pay
from emp2 A,
	(
		select
		from
		group by
	) B
where
AND A.pay < B.avg_pay;


select A.name, A.pay, B.avg_pay
from
	emp2 A, (select emp_type, Trunc(Avg(pay)) avg_pay
	from emp2
	group by emp_type) B
where A.emp_type = B.emp_type
AND A.pay < B.avg_pay;

-- emp2 내 pay 내 emp_type 평균 급여
select name, pay, emp_type, (select AVG(pay)
								from emp2
								where emp_type = A.emp_type)
from emp2 A;
-------------------------------------------------------------------
1.
student , department
이름이 'Anthony Hopkins' 인 학생과
1전공이 동일한 학생들의 정보 
(이름, 학과번호, 학과이름) 출력하기.
select *
from student

select *
from department

select 
	s.name AS "NAME",
	s.deptno1 AS "DEPTNO1",
	d.deptno AS "DEPTNO"
from student s, department d
where s.deptno1 = d.deptno
and s.deptno1 = (
	select deptno1
	from student
	where name = 'Anthony Hopkins'
)
order by s.name;


2.
professor, department 테이블 활용. 
이름이 'Meg Ryan' 인 교수보다 
나중에 입사한 사람의 
이름, 입사일, 학과명 을 출력하세요.
select *
from professor

select *
from department

select 
	p.name AS "NAME",
	p.hiredate AS "HIREDATE",
	d.dname AS "DNAME"
from professor p, department d
where p.deptno = d.deptno
and p.hiredate >
(
select hiredate
from professor
where name = 'Meg Ryan'
)
order by "HIREDATE"



3.
student 테이블, 1전공이 201번 학과의 평균 몸무게보다 몸무게가 많이 나가는 학생들의 이름과 몸무게 출력하세요.

select name, weight
from student
where weight > (
select AVG(weight)
from student
where deptno1 = 201
)
order by weight



4.
--emp2, dept2 테이블을 참고하여,
근무지역이 포항인 모든 사원들의 사번, 이름, 부서번호 출력하기!!

select *
from emp2

select *
from dept2

목적 = 조건에 맞는 직원 찾기
select empno, name, deptno
from emp2
where deptno in (                        --in으로 처리함 ( 조건에 맞는 직원 찾기)
				select dcode
				from dept2
				where area = 'Pohang Main Office')

목적 = 조건에 맞는 테이블 연결
select empno, name, deptno
from emp2 e, (                           -- 서브쿼리 위치가 from
			  select dcode
			  from dept2
			  where area = 'Pohang Main Office'
			  ) d
where e.deptno = d.dcode  -- 아래에서 두 열을 연결      join을 여기서 함 ( 조건에 맞는 테이블 연결 )


-- 서브쿼리 2

행번호 : row_number() over()
행번호 : row_number() over(order by 기준)

select *
from
(
select
	row_number() over() row_number,
	studno,
	name
from student
)
where row_number < 5;

select
	row_number() over() row_number,
	studno,
	name
from student
LIMIT 5;     --  열을 지정한 수까지만 보여준다


select
	row_number() over(order by height) row_number,
	studno,
	name,
	height
from student
limit 5

select
	row_number() over(order by height) row_number,
	studno,
	name,
	height
from student
limit 5 OFFSET 10;    -- limit 5개제한 offset 10개 건너뛰고 / 1페이지 2페이지 3페이지 이런 식으로 보여줄 때 활용

--페이징 공식 =    LIMIT 한페이지에 보여줄개수 OFFSET(페이지번호 - 1) * 한페이지에 보여줄 개수
                      10                       1            -1  
					  10                       2            -1      * 10
					  10                       3            -1      * 10

-- 학생들을 3명씩 한팀으로 지정하고 팀별로 조회하고 싶다
select *
from (
select
	row_number() over() row_number,
	ceil(row_number() over() / 3.0) team,
	studno,
	name,
	height
from student
)
where team = 3

--------------------
group by 집계 + subquery
부서별로 최대 급여

이름, 급여, 부서, 부서별 최대 급여
select A.ename, A.sal, A.deptno, B.max_sal
from emp A,
			(select deptno, max(sal) AS "max_sal"
			from emp
			group by deptno) B
where A.deptno = B.deptno

SELECT
    A.ename,
    A.sal,
    A.deptno,
    (
        SELECT MAX(B.sal)
        FROM emp B
        WHERE B.deptno = A.deptno
    ) AS "max_sal"
FROM emp A;


부서 번호, 부서 이름, 부서별 최대 급여
풀이과정
select deptno, MAX(sal)
from emp
group by deptno;

-- join
select A.deptno, A.dname, b.max_sal
from dept A, (select deptno, MAX(sal) max_sal
			  from emp
			  group by deptno) B
where A.deptno = B.deptno;
--subquery
SELECT
    e.deptno AS "부서 번호",
    MAX(e.sal) AS max_sal,
    (
        SELECT d.dname
        FROM dept d
        WHERE d.deptno = e.deptno
    ) AS "부서 이름"
FROM emp e
GROUP BY e.deptno;

select deptno, dname, max(sal)
from(
select  e.deptno, d.dname, e.sal
from emp e, dept d
where e.deptno = d.deptno
)
group by deptno, dname

--------------------------------------------------------------------
1.
student, department 테이블 활용
학과 이름, 학과별 최대키, 학과별 최대키를 가진 학생들의 이름과 키를 출력 하세요.
select *
from student
select *
from department

select 
	d.dname "DNAME",
	s.height "MAX_HEIGHT",
	s.name "NAME",
	s.height "HEIGHT"
from student s, department d
where s.deptno1 = d.deptno
and (deptno1, height)in (
						select
							deptno1, max(height)
						from student
						group by deptno1 
)
order by "MAX_HEIGHT" DESC

select D.dname, B.max_height, A.name, A.height
from student A, (select deptno1, max(height) max_height
				from student 
				group by deptno1) B, 
				department D        ----- from절임 여기까지
where A.deptno1 = B.deptno1          ---- 같다고 연결
and A.height = B.max_height        ------ 같다고 연결
and A.deptno1 = D.deptno;        -------같다고 연결


2.
student 테이블에서 학생의 키가 동일 학년의 평균 키 보다 큰 학생들의 학년과 이름과 키,
해당 학년의 평균 키를 출력 하세요.
(학년 컬럼으로 오름차순 정렬해서 출력하세요)
select *
from student


select
	s.grade AS "GRADE",
	S.name AS "NAME",
	s.height AS "HEIGHT",
	t.avg_height AS "AVG_HEIGHT"
from student s,
(
select grade, AVG(height) AS "avg_height"
from student
group by grade
) t
where s.grade = t.grade
and s.height > t.avg_height
order by s.grade


select A.grade, A.name, A.height, B.avg_height
from student A, (select grade, AVG(height) avg_height
				from student
				group by grade) B
where A.grade = B.grade
and A.height > B.avg_height
order by grade;


select A.grade, A.name, A.height, (select avg(height)
					from student B
					where B.grade = A.grade) avg_height
from student A
where A.height > (select avg(height)
					from student B
					where B.grade = A.grade)

-------------------------------------------------------

create table 테이블명
(
   컬럼명 컬럼타입 기타속성/제약,
   컬럼명 컬럼타입 기타속성/제약,
   컬럼명 컬럼타입 기타속성/제약,
   컬럼명 컬럼타입 기타속성/제약,
   컬럼명 컬럼타입 기타속성/제약,
   컬럼명 컬럼타입 기타속성/제약,
   컬럼명 컬럼타입 기타속성/제약,
   컬럼명 컬럼타입 기타속성/제약
);


postgreSQL 주요 데이터 타입 (컬럼타입)
	정수 	:  smallint, integer(int), bigint
	실수 	:  numeric(전체자리, 소수자리), real, double precision 
	문자		:  char(n) 고정길이, varchar(n) 가변길이, text 길이 제한 없이 문자열
	날짜    	:  date 날짜, time 시간, timestamp 날짜 + 시간
	논리     :  boolean (true | false)
	기타     :  json, jsonb, uuid ...등 (vector)

	* varchar(8)  : 문자 글자수 8자리가 저장 된다고 보면 됨

create table new_table1    --테이블 설계 정의    테이블 스키마
(
    no numeric(3), --3자리 숫자
	name varchar(8),  --8자리 문자
	birth date       -- 날짜 
	
)

select * from new_table1;

create table new_table2(
	no integer,
	name varchar(16),
	birth date,
	created_at timestamp DEFAULT now(), -- 생성일시 기본값 현재시간
	is_active boolean DEFAULT true    --논리형 기본값 참
);

select * from new_table2;

--테이블 목록 확인
select *
from information_schema.tables;

select table_name
from information_schema.tables;

select table_name
from information_schema.tables
where table_schema = 'public';

select table_name
from information_schema.tables
where table_schema = 'public'
and table_name LIKE '%emp%';

--------------------------------------
테이블 복사

create table AS ....

select * from dept2;

> dept2 테이블을 복사해서 dpt3 테이블을 생성하자
> 1) 테이블의 구조와 데이터까지 통으로 복사하는 방법
create table dept3
AS
select * from dept2;

select * from dept3;


> 2) 테이블 구조의 일부와 데이터
create table dept4
AS
select dcode, dname from dept2;

select * from dept4;
--where dcode IN (1001, 1002, 1003) 이렇게 써놨다면 저 범위에 맞는 애들만 가져왔을 거임

> 3) 테이블 구조만, 데이터는 제외
create table dept5
AS
select * from dept2
where 1=2;  --데이터 조회 안 되게 일부러 거짓 조건을 설정해둔 거 

select * from dept5;

> 4) 구조만 복사 포스트그레SQL 전용 (더 확실하게 복사함)
create table dept6 (LIKE dept2 INCLUDING ALL); --including ALL = 설정까지 다 가져옴 프라이머리키 같은 것들

select * from dept6;
----------------------------------------------
테이블 변경 (수정) -- 사실 테이블 수정할 일이 가끔만 있음

테이블은 애초에 변경하려고 만드는 게 아니라 애초에 데이터를 모집,설계를 해서 변경 없이 계속 사용하기 위해서 만들어두는 것
애초에 잘 만들어야 되는거지 변형을 주면 신경써야 되는 부분이 많음 
애초에 만들 때 변경할 일이 없게 잘 만들어놔야 함 처음부터

select * from dept4;
> loc 컬럼 추가
alter table dept4
add column loc varchar(32);

> lv 커럶 추가 기본값 1
alter table dept4
add column lv integer default 1;

> 컬럼 이름 변경 loc -> area
alter table dept4
rename column loc to area;

> 컬럼 타입 변경   area varchar32 -> varchar50

alter table dept4
alter column area type varchar(50);

> 컬럼 기본값 변경(제약/속성)
alter table dept4      
alter column lv set default 2;    -- 이미 만들어둔 상태에서 바꾼 건 이미 바뀐 게 바뀌는 게 아니라 그 다음부터 누가 추가하면 그게 2로 바뀜 기본값이

> 컬럼 삭제 lv 컬럼 삭제

alter table dept4
drop column lv;

> 테이블 이름 변경
alter table dept4
rename to dept4_new;
select * from dept4_new;

>테이블 포맷(초기화)
TRUNC = 소수점 밑을 버림
그런 것처럼
trucate table 테이블명;

truncate table dept4_new;
select * from dept4_new;
>테이블 삭제
drop table 테이블명;
drop table dept4_new;

drop table if exists dept5;
select * from dept5;
select * from dept6;
------------------------------------------
DML 테이블 내부의 데이터 조작

데이터(행단위) -> 컬럼값

저장 insert
수정 update
삭제 delete
병합 merge

insert into 테이블명(컬럼명, 컬럼명, ...)
values (데이터값, 데이터값, 데이터값 ...)

전체 컬럼에 데이터 저장하는 경우, 컬럼 순서에 맞춰서 저장하는 경우 -> 컬럼명 생략 가능
컬럼 개수가 맞지 않으면 컬럼 순서대로 앞에서부터 저장, 나머지는 기본값
우리가 FM대로 한다면 컬럼값은 무조건 맞춰주는 게 좋다.

insert into 테이블명(컬럼명, 컬럼명, ...)
values (데이터값, 데이터값, 데이터값 ...)

select * from new_table1;

insert into new_table1(no, name, birth)
values (1, 'name1', current_date);

insert into new_table1(no, name, birth) --컬럼 값 순서가 같아야하고 컬럼 타입이 같아야함 (혹시라도 잘못 넣었는데 운 없어서 형이 같으면 저장될 수도 있으니 주의)
values (2, 'name2', current_date);

insert into new_table1(no, name, birth) --컬럼 값 순서가 같아야하고 컬럼 타입이 같아야함 (혹시라도 잘못 넣었는데 운 없어서 형이 같으면 저장될 수도 있으니 주의)
values (3, 'name3', '2020-02-25'); --to_date() ::date 날짜 자동 타입 변환을 자동으로 해주기도 함

insert into new_table1
values (4, 'name4', current_date);

insert into new_table1
values (5, 'name5'); --명시되지 않았으면 null로 들어감 포스트그레SQL은

insert into new_table1
values (6, 'name6', null); -- 원래는 이럴 거면 null로 자리 채워야 됨

---------여러 데이터를 한번에 저장
insert into new_table1 
values
	(7, 'name7', null),
	(8, 'name8', current_date),
	(9, 'name9', '2021-12-31');
---------------------------------------
데이터 복사

다른 테이블에 있는 데이터를 조회해서 데이터를 복사하는 과정

select * from new_table1;
select * from new_table2;

insert into new_table2(no, name, birth) --5개 컬럼 존재 3개 컬럼 복사, 나머지 2개는 기본값(default)
select no, name, birth from new_table1;

insert into new_table2(no, name, birth) 
select no, name, birth from new_table1
where no <5;

insert into new_table2(no, name, birth)
select 10, 'name10', current_date;

-------------------------------------------------------------------------
데이터 수정 update

update 테이블명
set 컬럼명 = 값,
	컬럼명 = 값,
	컬럼명 = 값,
	컬럼명 = 값,
where 조건;

--dept2 복사 -> dept3
select * from dept3;

Seoul Branch Office -> Incheon Branch Office

update dept3
set area = 'Incheon Branch Office' -- 바꿀 이름
--select * from dept3 --바꾸기 전에 제발 확인하고 바꾸자
where area = 'Seoul Branch Office' -- 원래 이름 (기능의 범위 지정) 지정 안 하면 다 바뀜 

Sales1 Team -> Sales First Team

update dept3 
set dname = 'Sales First Team'
where dcode = '1008';
-- select * from dept3
-- where dname = 'Sales1 Team';
select * from dept3
-- delete update 처리 -> 타겟을 명확하게 지정하고 진행 -> 식별자|ㅣ기본키|PK역할 컬럼을 기준으로 처리
-- 조건을 실수로 누락하면 전체 데이터가 다 적용됨 주의!!!


--테이블 복사
create table professor2
AS
select * from professor;

select * from professor2;

> bonus 를 받는 교수들의 보너스 금액을 + 100 (100원 인상)

update professor2
-- set bonus = 200
set bonus = bonus + 100
where bonus is not null;

select * from professor2;

바꾸기 전 확인
select *
from professor2
where bonus is not null;

교수번호 1001인 사람에게 bonus 10만원을 더 인상하자
update professor2
set bonus = bonus + 10
-- select * from professor2;
where profno = 1001;

-----------
TCL
transaction

우리가 수행하는 쿼리의 한 단위

begin 트랜잭션 시작
commit 확정
rollback 취소(되돌리기)

계좌송금
A - 100만  
B + 100만 
쿼리를 두개 다 적어야 된다.
둘 다 만족시켜야 처리가 된다.
그 과정을 합쳐서 트랜잭션이라고 한다.

이 과정이 세트로 발생해야 되는데 그래서 하나로 묶어서 트랜잭션이라고 한다.
결제 결제정보 -> 
상품 결제완료 -> 
배송 배송지정준비

문제가 생기면 롤백, 문제가 없으면 커밋

pgAdmin 툴로 접근해서 sql 쿼리를 실행하고 있는데 기본값 Auto commit(우리가 실행하는 게 전부 다 실행하게 돼서 저장이 되는 거다)
우리가 begin으로 하면 확정이 바로 안 된다. 보고 할 수 있다.

begin -> commit
begin -> rollback

1) rollback

select * from new_table2;

begin; -- 이 한줄을 실행하고 그 다음에 실행
insert into new_table2 (no, name, birth) values(12, 'name11', current_date);
select * from new_table2;
commit;
rollback; 

3) DDL 테이블 생성,수정,삭제
begin;
drop table new_table2;  -- drop table rollback은 포스트그레SQL이 제공하는 거라 다른 DB는 제공 안 해줄 수 있음 드랍하면 인생 끝날 수 있음
rollback;
select * from new_table2;

원자성 = 제일 작은 거라 쪼갤 수 없다
그러니 트랜잭션으로 다 묶자

------------------------
데이터 삭제
delete

delete from 테이블명
where 조건; -- 내가 조건을 빼먹으면 그 안에 있는 데이터가 다 날라간다

select *
from dept3;


select *

delete 
from dept3
where dcode = '0001';

begin;
select *
-- delete
from dept3
where dcode = '1003';
rollback;

--삭제
truncate vs delete
delete : DML where 조건 적용후 삭제 가능   특정 행만 삭제       상대적으로 느림 (그래도 빠름)
truncate : DDL 전체 포맷 삭제             전체 초기화          빠름

* 트랜잭션 적용시 rollback 가능 ( 오라클 DB의 경우 truncate 적용시 바로 적용 돼버려서 주의해야 된다.)

---------------------------
ㅇㅇㅇ
select *
from celebrity
select *
from celebrity_sns

create table celebrity
(
	celebrity_id integer primary key, -- 중복 불가능한 기본키(primary key)
	name varchar(50) not null, -- 반드시 이름이 있어야 되니까 not null
	agency varchar(100) null -- null 생략 가능 어차피 알아서 null 허용해줌 // NULL 허용, 소속사가 없어도 등록 가능
)

create table celebrity_sns
(
	sns_id integer primary key,
	celebrity_id integer references celebrity(celebrity_id), -- celebrity 테이블에 있는 celebrity_id 열을 참조(references)한다. 
	platform varchar(30) not null,
	account varchar(100) not null
)

insert into celebrity
values 
	(1, '아이유', 'EDAM엔터테인먼트'),
	(2, '카리나', 'SM엔터테인먼트'),
	(3, '차은우', '판타지오')

insert into celebrity_sns
values
	(1, 1, 'Instagram', 'dlwlrma'),
	(2, 1, 'YouTube', '이지금'),
	(3, 2, 'Instagram', 'katarinabluu'),
	(4, 3, 'Instagram', 'eunwo.o_c')

select 
	y.name,
	s.platform,
	s.account
FROM celebrity y, celebrity_sns s
where y.celebrity_id = s.celebrity_id

update celebrity_sns
set account = 'karina_new'
where celebrity_id = 2
and platform = 'Instagram';

delete from celebrity_sns
where celebrity_id = 1
and platform = 'YouTube'

delete from celebrity
where celebrity_id = 1

delete from celebrity_sns
where celebrity_id = 1

SELECT
    constraint_name AS "제약조건 이름",
    table_name AS "테이블 이름"
FROM information_schema.table_constraints
WHERE table_name = 'celebrity_sns'
AND constraint_type = 'FOREIGN KEY'; -- FOREIGN KEY 대문자로 안 쓰면 안 먹음

alter table celebrity_sns -- 변경 테이블 (테이블을 변경하겠다)
drop constraint celebrity_sns_celebrity_id_fkey -- 드랍 제약 (제약을 없애겠다) 위 쿼리에서 알아낸 제약 이름을 drop constraint 옆에 쓰면 됨

alter table celebrity_sns 
add constraint celebrity_sns_celebrity_id_fkey -- 제약 추가
FOREIGN KEY (celebrity_id) -- FK 지정
references celebrity(celebrity_id) -- 참조
on delete cascade -- 부모 삭제하면 자식도 자동 삭제

delete from 'celebrity'
where celebrity_id = 2

insert into celebrity_sns
values (5, 3, 'YouTube', 'eunwoo_channel');

alter table celebrity_sns
drop constraint celebrity_sns_celebrity_id_fkey;

alter table celebrity_sns
add constraint celebrity_sns_celebrity_id_fkey
FOREIGN KEY (celebrity_id)
REFERENCES celebrity(celebrity_id)
on delete set null

delete from celebrity
where celebrity_id = 3;

insert into celebrity
values (3, '차은우', '판타지오')

alter table celebrity_sns
drop constraint celebrity_sns_celebrity_id_fkey

ALTER TABLE celebrity_sns
ADD CONSTRAINT celebrity_sns_celebrity_id_fkey
FOREIGN KEY (celebrity_id)
REFERENCES celebrity(celebrity_id)
on delete set null
on update cascade

update celebrity
set celebrity_id = 30
where celebrity_id = 3

UPDATE celebrity_sns
SET celebrity_id = 30
WHERE sns_id = 4;

update celebrity
set celebrity_id = 300
where celebrity_id = 30 

UPDATE celebrity_sns
SET account = 'eunwoo_official'

create sequence sns_id_seq
start with 10
increment by 1

select nextval('sns_id_seq')

insert into celebrity_sns
values (
	nextval('sns_id_seq'),
	300,
	'TikTok',
	'sample_account'
)

alter table celebrity_sns
alter column sns_id
set default nextval('sns_id_seq')

insert into celebrity_sns (celebrity_id, platform, account)
values (300, 'TikTok', 'new_account')

create table sns_test
(
	sns_id integer generated always as identity primary key,
	account varchar(100)
)

select *
from sns_test

insert into sns_test (account)
VALUES
    ('account_A'),
    ('account_B'),
    ('account_C');

INSERT INTO sns_test
VALUES (100, 'manual_account');

insert into sns_test (sns_id, account)
OVERRIDING SYSTEM VALUE
VALUES (100, 'manual_account');

CREATE TABLE sns_test2
(
    sns_id INTEGER GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    account VARCHAR(100)
);

select *
from sns_test2

INSERT INTO sns_test2 (sns_id, account)
VALUES (100, 'manual_account');

INSERT INTO sns_test2 (account)
VALUES ('auto_account');


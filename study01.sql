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
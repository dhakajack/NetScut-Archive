#temporal.pl: subroutines related to time
#Copyright (C) 1999 by John J. Welch
#This program is free software; you can redistribute it and/or
#modify it under the terms of version 2 of the the GNU General Public
#License as published by the Free Software Foundation.  This program is
#distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY;
#without even the implied warranty of MERCHANTABILITY or FITNESS FOR A
#PARTICULAR PURPOSE.  See the GNU General Public License for more details.
#The GNU General Public license can be obtained from the Free Software
#Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307,
#USA.

package Time;
sub new 
{
          my $type = shift;
          my @params = @_;
          my $self = {};
          $self->{'year'}   = $params[0];
          $self->{'month'}  = $params[1];
          $self->{'day'}    = $params[2];
	   $self->{'hour'}   = $params[3];
	   $self->{'minute'} = $params[4];          
          $self->{'second'} = $params[5];
          bless $self, $type;
}

package Date;
sub new 
{
          my $type = shift;
          my @params = @_;
          my $self = {};
          $self->{'year'}   = $params[0];
          $self->{'month'}  = $params[1];
          $self->{'day'}    = $params[2];
          bless $self, $type;
}


package main;

sub ConvertToDays
{
        local ($timeunit,$timequantity) = @_;
        local %daysina = ("wk",7,"mo",365.25/12,"yr",365.25);
        return ($daysina{$timeunit}*$timequantity);
}

sub TimeDifference
{
my ($present,$past)=@_;
my $now = new Time(split(/:/,$present));
my $then = new Time(split(/:/,$past));
my $result = new Time();

if ($now->{'second'} < $then->{'second'}){$now->{'second'} +=
60;$now->{'minute'}--};
$result->{'second'} = $now->{'second'} - $then->{'second'};
if ($now->{'minute'} < $then->{'minute'}){$now->{'minute'} +=
60;$now->{'hour'}--};
$result->{'minute'} = $now->{'minute'} - $then->{'minute'};
if ($now->{'hour'} < $then->{'hour'}){$now->{'hour'} += 24;
$now->{'day'}--};
$result->{'hour'} = $now->{'hour'} - $then->{'hour'};
if ($now->{'day'} < $then->{'day'}){$now->{'day'} += 30;
$now->{'month'}--};
$result->{'day'} = $now->{'day'} - $then->{'day'};
if ($now->{'month'} < $then->{'month'}){$now->{'month'} += 12;
$now->{'year'}--};
$result->{'month'} = $now->{'month'} - $then->{'month'};
$result->{'year'} = $now->{'year'} - $then->{'year'};
return(join(':',
$result->{'year'},$result->{'month'},$result->{'day'},
$result->{'hour'},$result->{'minute'},$result->{'second'}));
}

sub IsLeap
{
my ($year) = @_;
if (($year % 4) != 0){return false;}
if (($year % 100) == 0){if (($year % 400) != 0){return false;}}
return true;
}

sub DaysInMonth
{
my (@days_in_month);
my ($year) = @_;

@days_in_month=(31, IsLeap($year) ? 29:28 ,31,30,31,30,31,31,30,31,30,31);
return(@days_in_month);
}

sub DaysFromNewYear
#
{
my ($year,$month,$day)=@_;
my ($days_from_new_year) = 0;
@days_in_month=&DaysInMonth($year);
foreach $days (@days_in_month[0..$month-2])
   {$days_from_new_year += $days;}
return ($days_from_new_year+$day);
}

sub DateDifference 
#Yields the true number of days between two dates, accounting 
#accurately for differences in the lengths of months, as well
#as for each leap year in the period.
#INPUT:  a date in the form YY:MM:DD

{
my ($present,$past)=@_;
my $now = new Date(split(/:/,$present));
my $then = new Date(split(/:/,$past));
$deltadays = 
&DaysFromNewYear($now->{'year'},$now->{'month'},$now->{'day'}) - 
&DaysFromNewYear($then->{'year'},$then->{'month'},$then->{'day'});
for ($year=$then->{'year'};$year < $now->{'year'};$year++)
    {$deltadays += 365;
    if (IsLeap($year)){$deltadays++;}
    }
if (!($then->{'year'} && $then->{'month'} && $then->{'day'}))
     {$deltadays=0;}
return ($deltadays);
}

sub Days2YRMOWKDA
{
my ($days) =@_;
my ($yrmowkda);
$yrmowkda = int($days/365);
if ($yrmowkda >2){return $yrmowkda." year";}
$yrmowkda = int($days/30);
if ($yrmowkda){return $yrmowkda." month";}
$yrmowkda = int($days/7);
if ($yrmowkda){return $yrmowkda." week";}
return int($days)." day";
}

sub TimeElapsed
{
local ($MinutesElapsed)=@_;
return (int($MinutesElapsed/60),$MinutesElapsed%60);
}

sub Date2k
{
local ($prefix)=@_;
return "<input type=text name='".$prefix." Month' size=2 maxlength=2>
<input type=text name='".$prefix." Day' size=2 maxlength=2>
<input type=text name='".$prefix." Year' size=4 maxlength=4>";
}

sub DateNormal
{
local ($month,$day,$year)=@_;
local (@Month_Names)=
("January","February","March","April","May","June","July","August",
 "September","October","November","December");
if ($month < 1 || $month > 12 || $day < 1 || $day > 31 || $year < 1066 ||
    $year > 9999 || !$month)
#Note the Y10K bug and problems for events predating Norman Conquest
   {return ("an unspecified date");}
   else
   {return ($Month_Names[$month-1]." ".$day.", ".$year);}
}

sub QueryTime
{
local ($prefix)=@_;
return "<input type=text name='".$prefix." Hour' size=2 maxlength=2>
<input type=text name='".$prefix." Minute' size=2 maxlength=2>";
}

sub TimeNormal
{
local ($hours,$minutes)=@_;
if ($hours < 0 || $hours > 24 || $minutes < 0 or $minutes > 60)
  {
  return("an unspecified time");
  }
else
  {
  if ($hours > 12) 
    {
    $hours = $hours - 12;
    $designator = "p.m.";
    }
  else
    {
    $designator = "a.m.";
    }
  if ($hours == 0) {$hours = 12;}
  return (sprintf("%02d",$hours).":".sprintf("%02d",$minutes)."
".$designator); 
  }
}

sub TimeMilitary
{
local ($hours,$minutes)=@_;
if ($hours < 0 || $hours > 24 || $minutes < 0 or $minutes > 60)
  {return("an unspecified time");}
else
  {return (sprintf("%02d",$hours).":".sprintf("%02d",$minutes));}
}



1;

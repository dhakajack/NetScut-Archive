#!/usr/bin/perl
#system_data.cgi show stellar system data requested by find_systems.cgi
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

#Load subroutine libaries
push @INC,"/usr/u/k/kontakt/public-web/cgi-bin";
require("cgi-lib.pl");

#Date Structures
package StarSystem;
sub new 
{
          my $type = shift;
          my @params = @_;
          my $self = {};
          $self->{'name'}   = $params[0];
     	  $self->{'spectrum'} = $params[1];		
          $self->{'mass'}    = $params[2];
          $self->{'government'} = $params[3];
          $self->{'x'} = $params[4]; 
          $self->{'y'} = $params[5];
          $self->{'z'} = $params[6];
          bless $self, $type;
}

package main;

sub GetData()
{
  my ($search_for) = @_;
  open (INFILE, "systems.rc");
  $one_system = new StarSystem;
  while (<INFILE>)
  {
  if (substr($_,0,1) eq '#'){next}        
  chop;
  my (@one_line) = split /,/;
  $one_system = 
     new StarSystem($one_line[0],$one_line[3],$one_line[4],$one_line[5],$one_line[7],$one_line[8],$one_line[9]);
  if ($search_for eq $one_system->{'name'})
       {$found=true;
        last;
       }    
  }
  close(INFILE); 
  return();
}

sub DisplayPage
{
print &PrintHeader;
print<<"PAGE"
<!doctype html public "-//w3c//dtd html 4.0 transitional//en">
<html>
<head>
   <meta http-equiv="Content-Type" content="text/html;
charset=iso-8859-1">
   <meta name="GENERATOR" content="Lizard Boy 2000 Editor">
</head>
<body BGCOLOR="#000000">
<STYLE TYPE="text/css">
<!--
td {color:yellow;font-size:10pt;font-family:sans-serif;}
 -->
</STYLE>

<form name=system_data method=post
action=find_neighbor.cgi 
 target="lowerwindow" scrolling=auto>
<input type=hidden name=system value='$input{'system'}'>
<table cellspacing=0 cellpadding=0>
<tr><td colspan=2><B>SYSTEM DATA</B></td></tr>
<tr><td>NAME: </td><td>$one_system->{'name'}</td></tr>
<tr><td>MASS: </td><td>$one_system->{'mass'}</td></tr>
<tr><td>COORDS:</td>
<td>

	<table border=0 width=100%><tr>
	<td><B>X</B>:$one_system->{'x'} </td> 
	<td><B>Y</B>:$one_system->{'y'} </td>
	<td><B>Z</B>:$one_system->{'z'} </td></tr>
	</table> 
	
	
</td></tr>
<tr><td>SPECTRUM:</td><td>$one_system->{'spectrum'}</td></tr>
<tr><td>GOVERNMENT:</td>
	<td>$one_system->{'government'}</td></tr>
<tr><td colspan=2 valign=middle>

<table width=80% height=80%> 

<tr><td>

</td></tr></table>

</td></tr>

<tr><td><input type=submit name=submit_find value="Ships" width=100%></td>
<td><input type=submit name=submit_find value="Neighbors" width=100%></td></tr>
<tr><td><input type=submit name=submit_find value="Agents" width=100%></td>
<td><input type=submit name=submit_find value="Market Manipulation" width=100%></td></tr>


</table>
</form>
</body>
</html>
PAGE
}

sub GenerateError()
{
print &PrintHeader;
print "<HTML><HEAD></HEAD><BODY>Eror message</BODY></HTML>";
}

#main
&ReadParse(*input);
&GetData($input{'system'});
if ($found) {&DisplayPage()};
